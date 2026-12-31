"""Versioned integer risk rules (classification_spec.md). No floating point (NFR-01)."""

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
from typing import Any

from onboardx.domain.errors import PublishedRuleImmutableError, ValidationError
from onboardx.domain.validation import GEOGRAPHIES, INCOME_BANDS, OCCUPATION_CATEGORIES

MIN_AGE = 18
DRAFT = "DRAFT"
PUBLISHED = "PUBLISHED"
AGE_BUCKETS = ("18_25", "26_60", "61_PLUS")
FACTOR_VALUES: dict[str, tuple[str, ...]] = {
    "age": AGE_BUCKETS,
    "income_band": INCOME_BANDS,
    "occupation_category": OCCUPATION_CATEGORIES,
    "geography": GEOGRAPHIES,
}
BANDS = ("LOW", "MEDIUM", "HIGH")

Points = Mapping[str, Mapping[str, int]]


@dataclass(frozen=True)
class RuleVersion:
    version_id: str
    name: str
    status: str
    low_max: int
    medium_max: int
    points: Points
    published_at: str | None = None


@dataclass(frozen=True)
class RiskAssessment:
    rule_version: str
    age_years: int
    eligible: bool
    breakdown: dict[str, int]
    score: int
    band: str


RISK_V1 = RuleVersion(
    version_id="RISK-v1",
    name="RISK-v1",
    status=PUBLISHED,
    low_max=30,
    medium_max=55,
    points={
        "age": {"18_25": 15, "26_60": 5, "61_PLUS": 10},
        "income_band": {"BELOW_3L": 15, "3L_TO_10L": 10, "10L_TO_25L": 5, "ABOVE_25L": 15},
        "occupation_category": {
            "SALARIED": 5,
            "RETIRED": 5,
            "STUDENT": 10,
            "SELF_EMPLOYED": 15,
            "CASH_INTENSIVE_BUSINESS": 30,
        },
        "geography": {
            "DOMESTIC_METRO": 5,
            "DOMESTIC_NON_METRO": 10,
            "DOMESTIC_HIGH_RISK": 20,
            "FATF_GREY_LIST": 30,
            "FATF_BLACK_LIST": 60,
        },
    },
)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def age_in_years(date_of_birth: date, on: date) -> int:
    before_birthday = (on.month, on.day) < (date_of_birth.month, date_of_birth.day)
    return on.year - date_of_birth.year - (1 if before_birthday else 0)


def age_bucket(age: int) -> str | None:
    if age < MIN_AGE:
        return None
    if age <= 25:
        return "18_25"
    if age <= 60:
        return "26_60"
    return "61_PLUS"


def band_for(score: int, low_max: int, medium_max: int) -> str:
    if not (_is_int(score) and _is_int(low_max) and _is_int(medium_max)):
        raise TypeError("score and thresholds must be integers")
    if score <= low_max:
        return "LOW"
    if score <= medium_max:
        return "MEDIUM"
    return "HIGH"


def assess(
    rule: RuleVersion,
    date_of_birth: date,
    income_band: str,
    occupation_category: str,
    geography: str,
    on: date,
) -> RiskAssessment:
    age = age_in_years(date_of_birth, on)
    bucket = age_bucket(age)
    breakdown = {
        "age": rule.points["age"][bucket] if bucket else 0,
        "income_band": rule.points["income_band"][income_band],
        "occupation_category": rule.points["occupation_category"][occupation_category],
        "geography": rule.points["geography"][geography],
    }
    score = sum(breakdown.values())
    return RiskAssessment(
        rule_version=rule.version_id,
        age_years=age,
        eligible=bucket is not None,
        breakdown=breakdown,
        score=score,
        band=band_for(score, rule.low_max, rule.medium_max),
    )


def ensure_editable(rule: RuleVersion) -> None:
    if rule.status == PUBLISHED:
        raise PublishedRuleImmutableError(
            f"Rule version {rule.version_id} is published and cannot be changed",
            {"version_id": rule.version_id},
        )


def validate_rule_values(low_max: Any, medium_max: Any, points: Any) -> None:
    """Integers only; 0 <= low_max < medium_max; every factor value has non-negative points."""
    errors: dict[str, str] = {}
    if not (_is_int(low_max) and _is_int(medium_max)):
        errors["thresholds"] = "low_max and medium_max must be integers"
    elif not 0 <= low_max < medium_max:
        errors["thresholds"] = "require 0 <= low_max < medium_max"
    if not isinstance(points, Mapping) or set(points) != set(FACTOR_VALUES):
        errors["points"] = "must have exactly the factors " + ", ".join(FACTOR_VALUES)
    else:
        for factor, values in FACTOR_VALUES.items():
            table = points[factor]
            if not isinstance(table, Mapping) or set(table) != set(values):
                errors[f"points.{factor}"] = "must have exactly the values " + ", ".join(values)
            elif not all(_is_int(v) and v >= 0 for v in table.values()):
                errors[f"points.{factor}"] = "points must be non-negative integers"
    if errors:
        raise ValidationError("Rule values are invalid", {"fields": errors})
