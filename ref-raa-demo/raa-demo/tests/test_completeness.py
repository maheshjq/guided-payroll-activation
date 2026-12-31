"""Mandatory completeness (GOV-001 AUTH-068; placeholder catalogue, NON-AUTHORITATIVE)."""

import copy

import pytest

from conftest import VIEWS, fixture_layout
from domain.completeness import CATALOGUE_STATUS, PLACEHOLDER_CATALOGUE, check
from domain.validator import VIEW_BINDING_KEYS

UNDETERMINED = {"findings.oracle_by_skill", "governance.references", "governance.stage1_provenance"}


def test_catalogue_is_marked_non_authoritative():
    assert "NON-AUTHORITATIVE" in CATALOGUE_STATUS


def test_placeholder_holds_the_23_s3_mandatory_keys_and_no_undetermined_key():
    keys = {k for v in PLACEHOLDER_CATALOGUE.values() for k in v}
    assert len(keys) == 23
    assert keys.isdisjoint(UNDETERMINED)
    assert keys | UNDETERMINED == set().union(*VIEW_BINDING_KEYS.values())
    for view, required in PLACEHOLDER_CATALOGUE.items():
        assert set(required) <= VIEW_BINDING_KEYS[view]


@pytest.mark.parametrize("view", VIEWS)
def test_every_fixture_is_complete(view):
    assert check(fixture_layout(view), view) == []


def _without(layout, key, member=None):
    out = copy.deepcopy(layout)
    out["nodes"] = [n for n in out["nodes"] if not any(
        isinstance(v, dict) and v.get("$bind") == key and (member is None or v.get("member") == member)
        for v in n.get("props", {}).values())]
    return out


@pytest.mark.parametrize("view", VIEWS)
def test_each_mandatory_key_omission_is_detected(view):
    for key, need in PLACEHOLDER_CATALOGUE[view].items():
        if isinstance(need, int):
            errors = check(_without(fixture_layout(view), key), view)
            assert [(e.rule, e.path) for e in errors] == [("mandatory_binding_missing", key)]
        else:
            for member in need:
                errors = check(_without(fixture_layout(view), key, member), view)
                assert [(e.rule, e.path) for e in errors] == [("mandatory_binding_missing", f"{key}#{member}")]


def test_undetermined_key_omission_is_allowed():
    assert check(_without(fixture_layout("findings"), "findings.oracle_by_skill"), "findings") == []
    gov = _without(_without(fixture_layout("governance"), "governance.references"), "governance.stage1_provenance")
    assert check(gov, "governance") == []


def test_duplicate_binding_is_rejected():
    layout = fixture_layout("recommendations")
    layout["nodes"].append(copy.deepcopy(layout["nodes"][3]))
    errors = check(layout, "recommendations")
    assert [(e.rule, e.path) for e in errors] == [("binding_occurrence_mismatch", "recommendations.items")]


def test_report_status_members_counted_separately():
    layout = fixture_layout("overview")
    for n in layout["nodes"]:
        t = n["props"].get("text")
        if isinstance(t, dict) and t.get("member") == "cr":
            t["member"] = "s2"
    rules = sorted((e.rule, e.path) for e in check(layout, "overview"))
    assert rules == [("binding_occurrence_mismatch", "overview.report_status#s2"),
                     ("mandatory_binding_missing", "overview.report_status#cr")]


def test_garbage_input_reports_missing_not_crash():
    assert len(check("not a layout", "overview")) == 11
    assert check({}, "nope")[0].rule == "unknown_view"
