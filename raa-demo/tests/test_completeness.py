"""Mandatory completeness (ref-raa-demo GOV-001 AUTH-068; placeholder catalogue, NON-AUTHORITATIVE)."""

import copy

import pytest

from conftest import VIEWS, fixture_layout
from domain.completeness import CATALOGUE_STATUS, PLACEHOLDER_CATALOGUE, check
from domain.validator import VIEW_BINDING_KEYS

UNDETERMINED: set = set()  # in this repository every adapter key is mandatory


def test_catalogue_is_marked_non_authoritative():
    assert "NON-AUTHORITATIVE" in CATALOGUE_STATUS


def test_placeholder_holds_all_20_adapter_keys():
    keys = {k for v in PLACEHOLDER_CATALOGUE.values() for k in v}
    assert len(keys) == 20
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


def test_no_key_is_optional():
    for view in VIEWS:
        assert set(PLACEHOLDER_CATALOGUE[view]) == VIEW_BINDING_KEYS[view]


def test_duplicate_binding_is_rejected():
    layout = fixture_layout("recommendations")
    layout["nodes"].append(copy.deepcopy(layout["nodes"][3]))
    errors = check(layout, "recommendations")
    assert [(e.rule, e.path) for e in errors] == [("binding_occurrence_mismatch", "recommendations.items")]


def test_report_status_members_counted_separately():
    layout = fixture_layout("overview")
    for n in layout["nodes"]:
        t = n["props"].get("text")
        if isinstance(t, dict) and t.get("member") == "status":
            t["member"] = "task"
    rules = sorted((e.rule, e.path) for e in check(layout, "overview"))
    assert rules == [("binding_occurrence_mismatch", "overview.report_status#task"),
                     ("mandatory_binding_missing", "overview.report_status#status")]


def test_garbage_input_reports_missing_not_crash():
    assert len(check("not a layout", "overview")) == 9
    assert check({}, "nope")[0].rule == "unknown_view"
