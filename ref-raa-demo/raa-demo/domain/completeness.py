"""Mandatory-completeness check for proposed RAA layouts.

Newly written under GOV-001 AUTH-068 (HRD-054 D-54-2).

The APPLICATION, not the model, decides what a view must contain. This
module counts binding occurrences in a layout and compares them with a
catalogue. It never sees assurance values: the check is value-independent
and runs before the deterministic payload is built.

PLACEHOLDER_CATALOGUE IS NON-AUTHORITATIVE. It encodes the keys classified
as mandatory in the session-only S3 proposal (AUTH-067), pending the
separate HRD required by D-54-2. Undetermined keys (findings.oracle_by_skill,
governance.references, governance.stage1_provenance) are not required.
Label pairing, ordering and prominence rules are not implemented: they
await that HRD.
"""

from __future__ import annotations

from collections import Counter
from typing import Any, Mapping, Union

from domain.validator import ValidationError

# key -> required count, or key -> {member: required count}
Requirement = Union[int, Mapping[str, int]]
Catalogue = Mapping[str, Mapping[str, Requirement]]

CATALOGUE_STATUS = "PLACEHOLDER — NON-AUTHORITATIVE (pending the HRD-054 D-54-2 catalogue decision)"

PLACEHOLDER_CATALOGUE: Catalogue = {
    "overview": {
        "overview.outcome": 1,
        "overview.evaluation_outcome": 1,
        "overview.recall": 1,
        "overview.precision": 1,
        "overview.traceability": 1,
        "overview.reporter_criteria": 1,
        "overview.safety": 1,
        "overview.integrity": 1,
        "overview.report_status": {"s2": 1, "fv": 1, "cr": 1},
    },
    "findings": {
        "findings.functional_tests": 1,
        "findings.safety_tests": 1,
        "findings.oracle_items": 1,
        "findings.assurance_findings": 1,
        "findings.inspector_verification": 1,
        "findings.reporter_criteria": 1,
    },
    "governance": {
        "governance.decision_chain": 1,
        "governance.deviations": 1,
        "governance.qualifications": 1,
        "governance.open_items": 1,
        "governance.not_established": 1,
        "governance.stage2_integrity": 1,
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
