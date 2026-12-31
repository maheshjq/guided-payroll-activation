"""The six-step decision procedure and review/override rules (manual-review_spec.md)."""

import pytest

from onboardx.domain.decision import (
    DecisionInputs,
    decide,
    validate_band_override,
    validate_document_review,
    validate_override,
    validate_query,
)
from onboardx.domain.errors import ValidationError


def inputs(**kw):
    base = dict(eligible=True, hit_reason_codes=(), any_ambiguous=False, band="LOW", all_verified=True)
    base.update(kw)
    return DecisionInputs(**base)


def test_step1_under_18_is_rejected_before_anything_else():
    out = decide(inputs(eligible=False, hit_reason_codes=("AML_WATCHLIST_HIT",), band="HIGH"))
    assert (out.outcome, out.reason_codes) == ("REJECTED", ("AGE_BELOW_MINIMUM",))


@pytest.mark.ac("AC-05")
def test_ac05_step2_screening_hit_goes_to_manual_review_even_when_low():
    out = decide(inputs(hit_reason_codes=("AML_WATCHLIST_HIT",)))
    assert (out.outcome, out.reason_codes) == ("MANUAL_REVIEW", ("AML_WATCHLIST_HIT",))


def test_step3_ambiguous_classification_goes_to_manual_review():
    out = decide(inputs(any_ambiguous=True))
    assert (out.outcome, out.reason_codes) == ("MANUAL_REVIEW", ("AMBIGUOUS_CLASSIFICATION",))


@pytest.mark.parametrize(("band", "reason"), [("MEDIUM", "RISK_BAND_MEDIUM"), ("HIGH", "RISK_BAND_HIGH")])
def test_step4_medium_or_high_band_goes_to_manual_review(band, reason):
    out = decide(inputs(band=band, all_verified=False))
    assert (out.outcome, out.reason_codes) == ("MANUAL_REVIEW", (reason,))


def test_manual_review_reasons_are_collected_in_step_order():
    out = decide(inputs(hit_reason_codes=("PEP_MATCH",), any_ambiguous=True, band="HIGH"))
    assert out.reason_codes == ("PEP_MATCH", "AMBIGUOUS_CLASSIFICATION", "RISK_BAND_HIGH")


@pytest.mark.ac("AC-07")
def test_ac07_step5_low_all_verified_is_approved():
    out = decide(inputs())
    assert (out.outcome, out.reason_codes) == ("APPROVED", ())


def test_step6_low_not_yet_verified_waits():
    out = decide(inputs(all_verified=False))
    assert out.outcome is None
    assert out.reason_codes == ()


def test_override_validation():
    assert validate_override("APPROVE", "CLEARED_FALSE_POSITIVE", "Name differs on DOB") == "APPROVED"
    assert validate_override("REJECT", "POLICY_DECLINE", "Outside risk appetite") == "REJECTED"
    for bad in [("MAYBE", "POLICY_DECLINE", "long enough text"),
                ("APPROVE", "NOT_A_CODE", "long enough text"),
                ("APPROVE", "POLICY_DECLINE", "too short"),
                ("APPROVE", "POLICY_DECLINE", "x" * 501)]:
        with pytest.raises(ValidationError):
            validate_override(*bad)


def test_override_comment_boundaries():
    validate_override("APPROVE", "RISK_ACCEPTED_EDD", "x" * 10)
    validate_override("APPROVE", "RISK_ACCEPTED_EDD", "x" * 500)


def test_document_review_validation():
    assert validate_document_review("VERIFIED", None) is None
    assert validate_document_review("VERIFIED", "DOC_EXPIRED") is None
    assert validate_document_review("REJECTED", "DOC_ILLEGIBLE") == "DOC_ILLEGIBLE"
    with pytest.raises(ValidationError):
        validate_document_review("REJECTED", None)
    with pytest.raises(ValidationError):
        validate_document_review("REJECTED", "BLURRY")
    with pytest.raises(ValidationError):
        validate_document_review("MAYBE", None)


def test_band_override_and_query_validation():
    validate_band_override("HIGH", "RISK_ACCEPTED_EDD", "Adverse media found")
    with pytest.raises(ValidationError):
        validate_band_override("EXTREME", "RISK_ACCEPTED_EDD", "Adverse media found")
    with pytest.raises(ValidationError):
        validate_band_override("HIGH", "RISK_ACCEPTED_EDD", "short")
    assert validate_query("  Please send a clearer copy ") == "Please send a clearer copy"
    with pytest.raises(ValidationError):
        validate_query("   ")
    with pytest.raises(ValidationError):
        validate_query("x" * 501)
