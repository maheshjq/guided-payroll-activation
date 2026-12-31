"""UISpec generation service: prompt building, strict parsing and acceptance.

Newly written under ref-raa-demo GOV-001 AUTH-068 (HRD-054 D-54-1 to D-54-6).

Sequence (the model proposes, the application decides):

  1. build the request from approved context ONLY: component vocabulary and
     props, the view's binding keys, the approved labels and the view's
     fixture layout as an example (layout, labels and keys only);
  2. call the gateway;
  3. enforce the raw-response size cap BEFORE parsing;
  4. parse strictly: exactly one JSON object, no duplicate keys, no NaN or
     Infinity, no surrounding text, no code fences — nothing is repaired;
  5. validate with domain.validator, expecting layout_source "model";
  6. check mandatory completeness with domain.completeness.

This module never imports or calls the report adapter, never opens a
validation report and never sees an assurance value. It does not log,
print, cache or write prompts or responses.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

from ai.config import GatewayConfig
from ai.errors import GenerationError
from ai.gateway import ModelGateway
from ai.models import ComponentSpec, ModelRequest
from domain import completeness
from domain.validator import (
    APPROVED_VIEWS,
    COMPONENT_BINDING_KEYS,
    DATA_PROPS,
    LABEL_PROPS,
    MAX_NODES,
    VIEW_BINDING_KEYS,
    _APPROVED_LABELS,
    _SCHEMA,
    validate,
)

_FIXTURE_DIR = Path(__file__).resolve().parents[1] / "fixtures" / "layouts"
_EXAMPLES: dict[str, Path] = {v: _FIXTURE_DIR / f"{v}.json" for v in APPROVED_VIEWS}

# Component order is fixed so the prompt is deterministic.
_COMPONENT_ORDER = (
    "Heading", "Text", "Alert", "MetricTile",
    "FindingsTable", "EvidenceList", "StatusBadge", "RecommendationList",
)


def _prop_kind(spec: dict) -> dict:
    """Describe one prop from its schema definition (ref-raa-demo GOV-001 AUTH-073)."""
    ref = spec.get("$ref", "")
    if ref.endswith("/approvedLabel"):
        return {"kind": "approved_label"}
    if "/binding_" in ref:
        return {"kind": "binding"}
    if "enum" in spec:
        return {"kind": "fixed_options", "options": list(spec["enum"])}
    refs = [o.get("$ref", "") for o in spec.get("oneOf", [])]
    if refs and all(r.endswith("/approvedLabel") or "/binding_" in r for r in refs):
        return {"kind": "approved_label_or_binding"}
    return {"kind": "unsupported"}


def schema_props() -> dict[str, list[dict]]:
    """Every allowed prop for every component, read from the loaded UISpec
    schema: name, required flag and kind (with options for fixed values)."""
    out: dict[str, list[dict]] = {}
    for definition in (_SCHEMA.get("$defs") or {}).values():
        props_def = definition.get("properties", {})
        name = props_def.get("component", {}).get("const")
        props = props_def.get("props")
        if not isinstance(name, str) or not isinstance(props, dict):
            continue
        required = set(props.get("required", []))
        out[name] = [
            {"name": p, "required": p in required, **_prop_kind(spec)}
            for p, spec in sorted(props.get("properties", {}).items())
        ]
    return out


_SCHEMA_PROPS = schema_props()


def _load_example(view: str) -> Optional[dict]:
    path = _EXAMPLES.get(view)
    if path is None:
        return None
    try:
        with path.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def view_props(name: str, has_keys: bool) -> list[dict]:
    """The component's props as usable in one view (ref-raa-demo GOV-001 AUTH-074): with no
    binding key in the view, a label-or-binding prop is a label only."""
    out = []
    for prop in _SCHEMA_PROPS.get(name, []):
        if prop["kind"] == "approved_label_or_binding" and not has_keys:
            prop = {**prop, "kind": "approved_label"}
        out.append(prop)
    return out


def _usable(name: str, has_keys: bool) -> bool:
    """A component whose required binding prop has no key in the view is unusable there."""
    return has_keys or not any(p["required"] and p["kind"] == "binding" for p in _SCHEMA_PROPS.get(name, []))


def _components_for(view: str) -> tuple[ComponentSpec, ...]:
    view_keys = VIEW_BINDING_KEYS[view]
    out = []
    for name in _COMPONENT_ORDER:
        keys = tuple(sorted(COMPONENT_BINDING_KEYS.get(name, frozenset()) & view_keys))
        if not _usable(name, bool(keys)):
            continue
        out.append(ComponentSpec(
            name=name,
            data_props=tuple(sorted(DATA_PROPS.get(name, frozenset()))),
            label_props=tuple(sorted(LABEL_PROPS.get(name, frozenset()))),
            binding_keys=keys,
        ))
    return tuple(out)


def build_prompt(view: str, components: tuple[ComponentSpec, ...], keys: tuple[str, ...],
                 labels: tuple[str, ...], example: Optional[dict]) -> str:
    context = {
        "view": view,
        "components": [
            {"name": c.name, "data_props": list(c.data_props), "label_props": list(c.label_props),
             "binding_keys": list(c.binding_keys), "props": view_props(c.name, bool(c.binding_keys))}
            for c in components
        ],
        "view_binding_keys": list(keys),
        "approved_labels": list(labels),
        "example_layout": example,
    }
    return (
        "You arrange a dashboard layout. You do not see, invent or state any data value.\n"
        "Return exactly one JSON object and nothing else: no prose, no markdown, no code fences.\n"
        "Rules:\n"
        f'- Top level: {{"version": "raa-v0", "meta": {{"view": "{view}", "layout_source": "model"}}, "nodes": [...]}}.\n'
        f"- At most {MAX_NODES} nodes. Each node is {{\"component\": <name>, \"props\": {{...}}}} using only the listed components.\n"
        '- A data prop must be a binding {"$bind": <key>} using a key listed for that component. '
        'Text may bind only {"$bind": "overview.report_status", "member": "task"|"date"|"status"}.\n'
        "- Use only the props listed for a component; include every required prop. "
        "A fixed_options prop takes exactly one of its options.\n"
        "- Any literal text must be copied exactly from approved_labels.\n"
        "- Include every binding key in view_binding_keys exactly once (report_status: each member once).\n"
        "- Never output HTML, scripts, code or values.\n"
        "Context (JSON):\n"
        + json.dumps(context, ensure_ascii=False, sort_keys=True)
    )


def build_request(view: str, config: GatewayConfig) -> ModelRequest:
    if view not in APPROVED_VIEWS:
        raise GenerationError("layout_rejected", ("[unknown_view] <argument>",))
    components = _components_for(view)
    keys = tuple(sorted(VIEW_BINDING_KEYS[view]))
    labels = tuple(sorted(_APPROVED_LABELS))
    example = _load_example(view)
    return ModelRequest(
        view=view,
        components=components,
        view_binding_keys=keys,
        approved_labels=labels,
        example_layout=example,
        prompt=build_prompt(view, components, keys, labels, example),
        max_output_tokens=config.max_output_tokens,
        timeout_seconds=config.timeout_seconds,
    )


def _reject_constant(_: str) -> Any:
    raise ValueError("non-finite number")


def _no_duplicates(pairs: list[tuple[str, Any]]) -> dict:
    out: dict = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate key")
        out[k] = v
    return out


def parse_response(raw: Any, max_bytes: int) -> dict:
    """Strictly parse the raw model text into one JSON object. Never repairs."""
    if not isinstance(raw, str) or raw.strip() == "":
        raise GenerationError("invalid_response", ("[empty_or_non_text] <response>",))
    if len(raw.encode("utf-8")) > max_bytes:
        raise GenerationError("invalid_response", ("[response_size_limit] <response>",))
    try:
        value = json.loads(raw, object_pairs_hook=_no_duplicates, parse_constant=_reject_constant)
    except (ValueError, RecursionError):
        raise GenerationError("invalid_json", ("[invalid_json] <response>",)) from None
    if not isinstance(value, dict):
        raise GenerationError("invalid_json", ("[not_object] <response>",))
    return value


def generate_layout(view: str, gateway: ModelGateway, config: GatewayConfig) -> dict:
    """Return an accepted model layout, or raise GenerationError. No payload is touched."""
    request = build_request(view, config)
    try:
        response = gateway.generate(request)
    except GenerationError:
        raise
    except TimeoutError:
        raise GenerationError("timeout") from None
    except Exception:  # noqa: BLE001 — provider internals never reach the client
        raise GenerationError("provider_unavailable") from None
    layout = parse_response(getattr(response, "raw_text", None), config.max_output_bytes)
    result = validate(layout, view, expected_source="model")
    if not result.valid:
        raise GenerationError("layout_rejected", [f"[{e.rule}] {e.path}" for e in result.errors])
    missing = completeness.check(layout, view)
    if missing:
        raise GenerationError("completeness_rejected", [f"[{e.rule}] {e.path}" for e in missing])
    return layout
