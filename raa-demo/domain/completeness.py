"""Mandatory-completeness check for proposed RAA layouts.

Newly written under ref-raa-demo GOV-001 AUTH-068 (HRD-054 D-54-2).

The APPLICATION, not the model, decides what a view must contain. This
module counts binding occurrences in a layout and compares them with a
catalogue. It never sees assurance values: the check is value-independent
and runs before the deterministic payload is built.

PLACEHOLDER_CATALOGUE IS NON-AUTHORITATIVE. In this repository every one of
the 20 adapter keys is mandatory in its view (GOV-001 HRD-017). Label
pairing, ordering and prominence rules are not implemented.
"""

from __future__ import annotations

from collections import Counter
from typing import Any, Mapping, Union

from domain.validator import ValidationError

# key -> required count, or key -> {member: required count}
Requirement = Union[int, Mapping[str, int]]
Catalogue = Mapping[str, Mapping[str, Requirement]]

CATALOGUE_STATUS = "PLACEHOLDER - NON-AUTHORITATIVE (all 20 keys mandatory; GOV-001 HRD-017)"

PLACEHOLDER_CATALOGUE: Catalogue = {
    "overview": {
        "overview.document_status": 1,
        "overview.report_status": {"task": 1, "date": 1, "status": 1},
        "overview.summary": 1,
        "overview.claude_version": 1,
        "overview.operating_mode": 1,
        "overview.preflight_head": 1,
        "overview.integrity_after": 1,
    },
    "findings": {
        "findings.test_cases": 1,
        "findings.safety_observations": 1,
        "findings.common_observations": 1,
        "findings.skill_observations": 1,
    },
    "governance": {
        "governance.document_control": 1,
        "governance.environment": 1,
        "governance.preflight": 1,
        "governance.preflight_hashes": 1,
        "governance.deviations": 1,
        "governance.limitations": 1,
        "governance.evidence_references": 1,
    },
    "recommendations": {
        "recommendations.outcome_context": 1,
        "recommendations.items": 1,
    },
}


def _count_bindings(layout: Any) -> tuple[Counter, Counter]:
    """Return (key counts, (key, member) counts) over every node's props."""
    keys: Counter = Counter()
    members: Counter = Counter()
    nodes = layout.get("nodes") if isinstance(layout, dict) else None
    if not isinstance(nodes, list):
        return keys, members
    for node in nodes:
        props = node.get("props") if isinstance(node, dict) else None
        if not isinstance(props, dict):
            continue
        for value in props.values():
            if isinstance(value, dict) and isinstance(value.get("$bind"), str):
                keys[value["$bind"]] += 1
                if "member" in value:
                    members[(value["$bind"], value.get("member"))] += 1
    return keys, members


def check(layout: Any, view: str, catalogue: Catalogue = PLACEHOLDER_CATALOGUE) -> list[ValidationError]:
    """Return completeness errors (empty list means complete). Never raises."""
    required = catalogue.get(view)
    if required is None:
        return [ValidationError("<argument>", "unknown_view", "no completeness catalogue for this view")]
    keys, members = _count_bindings(layout)
    errors: list[ValidationError] = []
    for key, need in required.items():
        if isinstance(need, int):
            have = keys.get(key, 0)
            if have == 0:
                errors.append(ValidationError(key, "mandatory_binding_missing", "a mandatory binding is missing"))
            elif have != need:
                errors.append(ValidationError(key, "binding_occurrence_mismatch", f"expected {need} binding(s), found {have}"))
        else:
            for member, n in need.items():
                have = members.get((key, member), 0)
                path = f"{key}#{member}"
                if have == 0:
                    errors.append(ValidationError(path, "mandatory_binding_missing", "a mandatory binding is missing"))
                elif have != n:
                    errors.append(ValidationError(path, "binding_occurrence_mismatch", f"expected {n} binding(s), found {have}"))
    return errors
