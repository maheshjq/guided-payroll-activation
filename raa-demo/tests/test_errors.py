"""Safe error model (ref-raa-demo GOV-001 AUTH-068, HRD-054 D-54-3)."""

import pytest

from ai.errors import CATEGORIES, GenerationError

EXPECTED = {
    "provider_unavailable": (503, "provider_unavailable"),
    "authentication_failed": (502, "provider_authentication_failed"),
    "rate_limited": (503, "provider_rate_limited"),
    "timeout": (504, "provider_timeout"),
    "invalid_response": (502, "invalid_model_response"),
    "invalid_json": (422, "invalid_json"),
    "layout_rejected": (422, "layout_rejected"),
    "completeness_rejected": (422, "completeness_rejected"),
    "configuration_error": (503, "generation_unavailable"),
}


def test_exactly_the_nine_categories():
    assert set(CATEGORIES) == set(EXPECTED)


@pytest.mark.parametrize("category", sorted(EXPECTED))
def test_fixed_status_slug_and_message(category):
    err = GenerationError(category)
    status, slug = EXPECTED[category]
    assert err.status == status
    assert err.body() == {"error": slug, "detail": CATEGORIES[category].message}


def test_details_are_rule_paths_only():
    err = GenerationError("layout_rejected", ["[label_not_approved] nodes[2].props.label"])
    assert err.body() == {"error": "layout_rejected", "detail": ["[label_not_approved] nodes[2].props.label"]}


def test_unknown_category_falls_back_to_a_fixed_safe_category():
    assert GenerationError("something else").category == "invalid_response"
