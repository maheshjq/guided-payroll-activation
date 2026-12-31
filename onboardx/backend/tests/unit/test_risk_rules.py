"""Integer risk scoring, bands and rule immutability (AC-06, NFR-01)."""

from datetime import date

import pytest

from onboardx.domain.errors import PublishedRuleImmutableError, ValidationError
from onboardx.domain.risk_rules import (
    RISK_V1,
    RuleVersion,
    age_bucket,
    age_in_years,
    assess,
    band_for,
    ensure_editable,
    validate_rule_values,
)

ON = date(2026, 6, 1)


def dob_for_age(age):
    return date(ON.year - age, 1, 15)


@pytest.mark.ac("AC-06")
def test_ac06_1_salaried_metro_scores_25_low():
    result = assess(RISK_V1, dob_for_age(30), "3L_TO_10L", "SALARIED", "DOMESTIC_METRO", ON)
    assert result.score == 25
    assert result.band == "LOW"
    assert result.rule_version == "RISK-v1"
    assert result.breakdown == {"age": 5, "income_band": 10, "occupation_category": 5, "geography": 5}


@pytest.mark.ac("AC-06")
def test_ac06_2_score_55_is_medium_boundary():
    result = assess(RISK_V1, dob_for_age(22), "BELOW_3L", "SELF_EMPLOYED", "DOMESTIC_NON_METRO", ON)
    assert (result.score, result.band) == (55, "MEDIUM")


@pytest.mark.ac("AC-06")
def test_ac06_3_cash_intensive_high_risk_scores_70_high():
    result = assess(RISK_V1, dob_for_age(40), "ABOVE_25L", "CASH_INTENSIVE_BUSINESS", "DOMESTIC_HIGH_RISK", ON)
    assert (result.score, result.band) == (70, "HIGH")


@pytest.mark.ac("AC-06")
@pytest.mark.parametrize(
    ("score", "band"),
    [(0, "LOW"), (30, "LOW"), (31, "MEDIUM"), (55, "MEDIUM"), (56, "HIGH"), (200, "HIGH")],
)
def test_ac06_4_band_boundaries(score, band):
    assert band_for(score, RISK_V1.low_max, RISK_V1.medium_max) == band


def test_band_inputs_must_be_integers():
    with pytest.raises(TypeError):
        band_for(30.5, 30, 55)


def test_age_in_whole_years_respects_birthday():
    assert age_in_years(date(2008, 6, 1), ON) == 18
    assert age_in_years(date(2008, 6, 2), ON) == 17
    assert age_in_years(date(2000, 2, 29), date(2026, 2, 28)) == 25


@pytest.mark.parametrize(
    ("age", "bucket"),
    [(17, None), (18, "18_25"), (25, "18_25"), (26, "26_60"), (60, "26_60"), (61, "61_PLUS")],
)
def test_age_buckets(age, bucket):
    assert age_bucket(age) == bucket


def test_under_18_is_ineligible_and_scores_no_age_points():
    result = assess(RISK_V1, dob_for_age(16), "BELOW_3L", "STUDENT", "DOMESTIC_METRO", ON)
    assert result.eligible is False
    assert result.age_years == 16
    assert result.breakdown["age"] == 0


def test_published_version_cannot_be_edited():
    assert RISK_V1.status == "PUBLISHED"
    with pytest.raises(PublishedRuleImmutableError) as exc:
        ensure_editable(RISK_V1)
    assert exc.value.code == "RULE_VERSION_IMMUTABLE"


def test_draft_version_is_editable():
    draft = RuleVersion("RISK-v2", "draft", "DRAFT", 30, 55, RISK_V1.points)
    ensure_editable(draft)


def test_validate_rule_values_accepts_v1():
    validate_rule_values(RISK_V1.low_max, RISK_V1.medium_max, RISK_V1.points)


@pytest.mark.parametrize(
    ("low", "medium"),
    [(30.0, 55), (30, 55.5), (True, 55), (55, 30), (-1, 55)],
)
def test_validate_rule_values_rejects_floats_and_bad_thresholds(low, medium):
    with pytest.raises(ValidationError):
        validate_rule_values(low, medium, RISK_V1.points)


def test_validate_rule_values_rejects_float_points_and_missing_values():
    points = {k: dict(v) for k, v in RISK_V1.points.items()}
    points["geography"]["FATF_BLACK_LIST"] = 60.0
    with pytest.raises(ValidationError):
        validate_rule_values(30, 55, points)
    points = {k: dict(v) for k, v in RISK_V1.points.items()}
    del points["age"]["61_PLUS"]
    with pytest.raises(ValidationError):
        validate_rule_values(30, 55, points)
