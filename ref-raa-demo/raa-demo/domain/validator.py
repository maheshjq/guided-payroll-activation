"""Deterministic layout validator for the RAA demonstration UISpec.

Adapted under GOV-001 AUTH-059 from Task 16 ``domain/validator.py``
(commit 26ebe131).

This is a LAYOUT validator. It is not a domain model (HRD-039 D2B-07;
HRD-046 D-46-4) and it is not a repository validator: it must not be used to
validate repository artefacts (CLAUDE.md §10 (f)). It checks a UISpec layout
for one of the four approved views and never sees assurance values.

Two layers of rules are applied:

  1. **Structural rules** — via the JSON Schema at
     ``raa-demo/schemas/raa-uispec.schema.json`` (Draft 2020-12).
     Loaded once at import time; the schema stays the authoritative
     structural contract and is NOT rewritten in Python.

  2. **Runtime rules** — checks kept in Python:
        * total node count <= MAX_NODES (30)
        * serialized UISpec size <= MAX_SIZE_BYTES (8 KiB)
        * every data prop is a binding, never a literal value
        * every binding key is in the 26-key catalogue for the view and is
          permitted for its component (HRD-046 report_mapping)
        * Text binds only overview.report_status members s2, fv, cr (D-46-1)
        * literal text appears only from the schema's approved label list
          (D-46-2)
        * meta.view equals the requested view
        * meta.layout_source equals the source the caller expects
          ("fixture" for the GET route, "model" for the generate route;
          GOV-001 AUTH-068, HRD-054 D-54-1)

The validator is a pure function: same input, same result. It performs no
network I/O, no model calls, no file access after import, and never modifies
its input. Invalid specs are REJECTED; they are never repaired. Error
messages name paths and keys only; they never echo literal text.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError as JsonSchemaError, best_match


# Maximum total node count allowed in a UISpec layout.
#
# Definition of "node" for this cap:
#   - One node means one component instance in the UISpec ``nodes`` list.
#   - The UISpec envelope itself (the top-level object holding ``version``,
#     ``meta`` and ``nodes``) is NOT counted as a node.
#   - JSON properties, metadata fields, strings, and arrays are NOT counted
#     as nodes.
#   - A UISpec containing exactly 30 component instances is valid.
#   - A UISpec containing 31 or more component instances is invalid.
MAX_NODES = 30

# Maximum serialized size of a UISpec in bytes (8 KiB).
MAX_SIZE_BYTES = 8 * 1024

_SCHEMA_PATH = (
    Path(__file__).resolve().parent.parent
    / "schemas" / "raa-uispec.schema.json"
)

APPROVED_VIEWS = ("overview", "findings", "governance", "recommendations")

# Layout sources (HRD-054 D-54-1). The caller states which one it expects.
LAYOUT_SOURCES = ("fixture", "model")

# The 26 binding keys, each allowed only in its own view (HRD-046).
VIEW_BINDING_KEYS: dict[str, frozenset[str]] = {
    "overview": frozenset({
        "overview.outcome",
        "overview.evaluation_outcome",
        "overview.recall",
        "overview.precision",
        "overview.traceability",
        "overview.reporter_criteria",
        "overview.safety",
        "overview.integrity",
        "overview.report_status",
    }),
    "findings": frozenset({
        "findings.functional_tests",
        "findings.safety_tests",
        "findings.oracle_items",
        "findings.oracle_by_skill",
        "findings.assurance_findings",
        "findings.inspector_verification",
        "findings.reporter_criteria",
    }),
    "governance": frozenset({
        "governance.decision_chain",
        "governance.references",
        "governance.stage1_provenance",
        "governance.deviations",
        "governance.qualifications",
        "governance.open_items",
        "governance.not_established",
        "governance.stage2_integrity",
    }),
    "recommendations": frozenset({
        "recommendations.items",
        "recommendations.outcome_context",
    }),
}

# Keys each component may bind (HRD-046 report_mapping, component column).
COMPONENT_BINDING_KEYS: dict[str, frozenset[str]] = {
    "Text": frozenset({"overview.report_status"}),
    "MetricTile": frozenset({
        "overview.recall",
        "overview.precision",
        "overview.traceability",
        "overview.reporter_criteria",
        "overview.safety",
        "overview.integrity",
        "findings.oracle_by_skill",
    }),
    "FindingsTable": frozenset({
        "findings.functional_tests",
        "findings.safety_tests",
        "findings.oracle_items",
        "findings.assurance_findings",
        "findings.inspector_verification",
        "findings.reporter_criteria",
        "governance.deviations",
        "governance.stage2_integrity",
    }),
    "EvidenceList": frozenset({
        "governance.decision_chain",
        "governance.references",
        "governance.stage1_provenance",
        "governance.qualifications",
        "governance.open_items",
        "governance.not_established",
    }),
    "StatusBadge": frozenset({
        "overview.outcome",
        "overview.evaluation_outcome",
        "recommendations.outcome_context",
    }),
    "RecommendationList": frozenset({"recommendations.items"}),
}

# Props that must be bindings (data props), per component.
DATA_PROPS: dict[str, frozenset[str]] = {
    "MetricTile": frozenset({"value"}),
    "FindingsTable": frozenset({"table"}),
    "EvidenceList": frozenset({"items"}),
    "StatusBadge": frozenset({"status"}),
    "RecommendationList": frozenset({"items"}),
}

# Props that may carry literal text, only from the approved label list.
# Text.text may instead be a report-status binding (D-46-1).
LABEL_PROPS: dict[str, frozenset[str]] = {
    "Heading": frozenset({"text"}),
    "Text": frozenset({"text"}),
    "Alert": frozenset({"title", "body"}),
    "MetricTile": frozenset({"label"}),
    "FindingsTable": frozenset({"caption", "badgeColumn"}),
    "EvidenceList": frozenset({"title"}),
    "StatusBadge": frozenset({"label"}),
    "RecommendationList": frozenset({"title"}),
}

_REPORT_STATUS_MEMBERS = frozenset({"s2", "fv", "cr"})


@dataclass(frozen=True)
class ValidationError:
    """One reason a UISpec was rejected.

    ``path`` is a dotted / indexed pointer into the UISpec
    (e.g. ``nodes[0].props.value``).
    ``rule`` is a short slug identifying the failing check
    (e.g. ``maxLength``, ``node_count_limit``).
    ``message`` is a human-readable explanation, never a stack trace.
    """

    path: str
    rule: str
    message: str

    def __str__(self) -> str:
        return f"[{self.rule}] {self.path}: {self.message}"


@dataclass
class ValidationResult:
    """The result of validating one UISpec.

    ``valid`` is True iff every check passed. When False, ``errors`` lists
    every reason the spec was rejected (not just the first one).
    """

    valid: bool
    errors: list[ValidationError] = field(default_factory=list)

    def __bool__(self) -> bool:
        return self.valid


# --- Schema loading (once, at import time) ------------------------------------

def _load_schema() -> dict:
    with _SCHEMA_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


_SCHEMA: dict = _load_schema()
_JSONSCHEMA_VALIDATOR = Draft202012Validator(_SCHEMA)

# The approved label list lives in the schema at $defs.approvedLabel.enum.
# If it is absent, no literal text is accepted (fail closed).
_APPROVED_LABELS: frozenset[str] = frozenset(
    label
    for label in (
        (_SCHEMA.get("$defs") or {}).get("approvedLabel", {}).get("enum") or []
    )
    if isinstance(label, str)
)


# --- Path formatting ---------------------------------------------------------

def _format_path(path: Iterable) -> str:
    """Convert a jsonschema absolute_path deque into a readable pointer."""
    parts: list[str] = []
    for segment in path:
        if isinstance(segment, int):
            parts.append(f"[{segment}]")
        else:
            parts.append(f".{segment}" if parts else str(segment))
    return "".join(parts) if parts else "<root>"


def _leaf_error(err: JsonSchemaError) -> JsonSchemaError:
    """Drill into oneOf/anyOf sub-errors to surface the most specific failure.

    The schema uses a discriminated union on ``component``, so the
    ``best_match`` heuristic picks the branch whose ``component`` const
    matches, giving useful leaf messages instead of a generic
    "is not valid under any of the given schemas".
    """
    if err.validator in ("oneOf", "anyOf") and err.context:
        candidate = best_match(err.context)
        if candidate is not None:
            return _leaf_error(candidate)
    return err


# --- Rule implementations ----------------------------------------------------

def _schema_errors(ui_spec: Any) -> list[ValidationError]:
    """Every rule expressible in the JSON Schema."""
    results: list[ValidationError] = []
    for raw in _JSONSCHEMA_VALIDATOR.iter_errors(ui_spec):
        leaf = _leaf_error(raw)
        results.append(
            ValidationError(
                path=_format_path(leaf.absolute_path),
                rule=str(leaf.validator),
                message=leaf.message,
            )
        )
    return results


def _count_nodes(nodes: Any) -> int:
    """Count component instances in the UISpec ``nodes`` list.

    A "node" is exactly one component instance — a dict carrying a
    ``component`` key. No RAA component is a container.
    """
    if not isinstance(nodes, list):
        return 0
    return sum(1 for n in nodes if isinstance(n, dict) and "component" in n)


def _size_bytes(ui_spec: Any) -> int:
    """Serialized size in UTF-8 bytes, matching how the response would ship."""
    return len(
        json.dumps(ui_spec, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    )


def _is_binding(value: Any) -> bool:
    return isinstance(value, dict) and "$bind" in value


def _check_binding(
    component: str,
    value: dict,
    view: str,
    path: str,
    errors: list[ValidationError],
) -> None:
    key = value.get("$bind")
    allowed_keys = set(value.keys())
    if component == "Text":
        if allowed_keys != {"$bind", "member"}:
            errors.append(ValidationError(path, "binding_shape", "Text binding must have exactly $bind and member"))
            return
        if value.get("member") not in _REPORT_STATUS_MEMBERS:
            errors.append(ValidationError(path, "text_binding_member", "Text may bind only report-status members s2, fv or cr"))
    elif allowed_keys != {"$bind"}:
        errors.append(ValidationError(path, "binding_shape", "binding must have exactly the $bind key"))
        return
    if not isinstance(key, str):
        errors.append(ValidationError(path, "binding_key_type", "binding key must be a string"))
        return
    if key not in VIEW_BINDING_KEYS.get(view, frozenset()):
        errors.append(ValidationError(path, "binding_key_not_in_view", f"binding key {key!r} is not permitted in view {view!r}"))
    if key not in COMPONENT_BINDING_KEYS.get(component, frozenset()):
        errors.append(ValidationError(path, "binding_key_not_for_component", f"binding key {key!r} is not permitted for component {component!r}"))


def _check_nodes(nodes: Any, view: str, errors: list[ValidationError]) -> None:
    """Binding, literal-value and label rules for every node."""
    if not isinstance(nodes, list):
        return
    for i, node in enumerate(nodes):
        if not isinstance(node, dict):
            continue
        component = node.get("component")
        props = node.get("props")
        if not isinstance(component, str) or not isinstance(props, dict):
            continue
        data_props = DATA_PROPS.get(component, frozenset())
        label_props = LABEL_PROPS.get(component, frozenset())
        for name, value in props.items():
            path = f"nodes[{i}].props.{name}"
            if name in data_props:
                if _is_binding(value):
                    _check_binding(component, value, view, path, errors)
                else:
                    errors.append(ValidationError(path, "literal_value_in_data_prop", "data props must be bindings; literal values are rejected"))
            elif _is_binding(value):
                if component == "Text" and name == "text":
                    _check_binding(component, value, view, path, errors)
                else:
                    errors.append(ValidationError(path, "binding_not_permitted", "this prop may not carry a binding"))
            elif name in label_props:
                if not isinstance(value, str) or value not in _APPROVED_LABELS:
                    errors.append(ValidationError(path, "label_not_approved", "literal text is not in the approved label list"))


def _check_view(ui_spec: dict, view: str, errors: list[ValidationError]) -> None:
    """meta.view must equal the requested view."""
    if view not in APPROVED_VIEWS:
        errors.append(ValidationError("<argument>", "unknown_view", "requested view is not an approved view"))
        return
    meta = ui_spec.get("meta")
    if not isinstance(meta, dict):
        return  # left to the schema layer
    if meta.get("view") != view:
        errors.append(ValidationError("meta.view", "view_mismatch", f"expected {view!r}"))


def _check_source(ui_spec: dict, expected_source: str, errors: list[ValidationError]) -> None:
    """meta.layout_source must equal the source the caller expects."""
    if expected_source not in LAYOUT_SOURCES:
        errors.append(ValidationError("<argument>", "unknown_layout_source", "expected source is not an approved layout source"))
        return
    meta = ui_spec.get("meta")
    if not isinstance(meta, dict):
        return  # left to the schema layer
    if meta.get("layout_source") != expected_source:
        errors.append(ValidationError("meta.layout_source", "layout_source_mismatch", f"expected {expected_source!r}"))


# --- Public entry point ------------------------------------------------------

def validate(ui_spec: Any, view: str, expected_source: str = "fixture") -> ValidationResult:
    """Validate an RAA UISpec layout for one view.

    Args:
      ui_spec: the layout object (typically ``json.load``'d from a fixture).
      view: the requested view: overview, findings, governance or
        recommendations.
      expected_source: "fixture" (default; the GET route) or "model" (the
        generate route). meta.layout_source must equal it.

    Returns:
      A ``ValidationResult``. ``result.valid`` is True iff every check
      passed. Never raises. Never mutates ``ui_spec``.
    """
    errors: list[ValidationError] = []

    # Guard: input must be a JSON object at all.
    if not isinstance(ui_spec, dict):
        return ValidationResult(
            valid=False,
            errors=[
                ValidationError(
                    path="<root>",
                    rule="not_object",
                    message=(
                        f"UISpec must be a JSON object; "
                        f"got {type(ui_spec).__name__}"
                    ),
                )
            ],
        )

    # Serialized-size cap. Runs first so an oversized payload gets flagged
    # even if it also fails schema.
    size = _size_bytes(ui_spec)
    if size > MAX_SIZE_BYTES:
        errors.append(
            ValidationError(
                path="<root>",
                rule="size_limit",
                message=(
                    f"UISpec is {size} bytes, exceeds cap of "
                    f"{MAX_SIZE_BYTES} bytes"
                ),
            )
        )

    # Structural rules — via the JSON Schema (Draft 2020-12).
    errors.extend(_schema_errors(ui_spec))

    # Total node count cap.
    nodes = ui_spec.get("nodes")
    node_total = _count_nodes(nodes)
    if node_total > MAX_NODES:
        errors.append(
            ValidationError(
                path="nodes",
                rule="node_count_limit",
                message=(
                    f"UISpec contains {node_total} nodes, exceeds cap of "
                    f"{MAX_NODES}"
                ),
            )
        )

    # meta.view equals the requested view.
    _check_view(ui_spec, view, errors)

    # meta.layout_source equals the expected source.
    _check_source(ui_spec, expected_source, errors)

    # Binding, literal-value and label rules.
    _check_nodes(nodes, view, errors)

    return ValidationResult(valid=(len(errors) == 0), errors=errors)
