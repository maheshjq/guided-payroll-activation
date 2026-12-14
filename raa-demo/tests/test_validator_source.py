"""layout_source contract (ref-raa-demo GOV-001 AUTH-068, HRD-054 D-54-1)."""

import pytest

from conftest import VIEWS, fixture_layout, model_layout
from domain.validator import validate


@pytest.mark.parametrize("view", VIEWS)
def test_fixture_layouts_still_valid_with_default_source(view):
    assert validate(fixture_layout(view), view).valid


@pytest.mark.parametrize("view", VIEWS)
def test_model_layout_valid_only_when_model_expected(view):
    assert validate(model_layout(view), view, expected_source="model").valid
    result = validate(model_layout(view), view)
    assert not result.valid
    assert [(e.rule, e.path) for e in result.errors] == [("layout_source_mismatch", "meta.layout_source")]


def test_fixture_layout_rejected_when_model_expected():
    result = validate(fixture_layout("overview"), "overview", expected_source="model")
    assert [(e.rule, e.path) for e in result.errors] == [("layout_source_mismatch", "meta.layout_source")]


def test_unknown_expected_source_rejected():
    result = validate(fixture_layout("overview"), "overview", expected_source="ai")
    assert ("unknown_layout_source", "<argument>") in [(e.rule, e.path) for e in result.errors]


def test_other_sources_rejected_by_schema():
    layout = fixture_layout("overview")
    layout["meta"]["layout_source"] = "generated"
    assert not validate(layout, "overview").valid
