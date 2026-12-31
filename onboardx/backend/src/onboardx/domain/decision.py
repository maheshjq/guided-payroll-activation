"""Decision procedure and the rules for human review actions (manual-review_spec.md)."""

from dataclasses import dataclass

from onboardx.domain.errors import ValidationError
from onboardx.domain.lifecycle import State
from onboardx.domain.risk_rules import BANDS

AGE_BELOW_MINIMUM = "AGE_BELOW_MINIMUM"
AMBIGUOUS_CLASSIFICATION = "AMBIGUOUS_CLASSIFICATION"
BAND_REASONS = {"MEDIUM": "RISK_BAND_MEDIUM", "HIGH": "RISK_BAND_HIGH"}

DOCUMENT_REVIEW_DECISIONS = ("VERIFIED", "REJECTED")
DOCUMENT_REJECTION_REASONS = ("DOC_ILLEGIBLE", "DOC_EXPIRED", "DOC_MISMATCH", "DOC_INCOMPLETE")
OVERRIDE_DECISIONS = {"APPROVE": State.APPROVED, "REJECT": State.REJECTED}
OVERRIDE_REASON_CODES = (
    "CLEARED_FALSE_POSITIVE",
    "RISK_ACCEPTED_EDD",
    "CONFIRMED_WATCHLIST_MATCH",
    "INSUFFICIENT_DOCUMENTATION",
    "POLICY_DECLINE",
)
COMMENT_MIN, COMMENT_MAX = 10, 500
QUERY_MAX = 500


@dataclass(frozen=True)
class DecisionInputs:
    eligible: bool
    hit_reason_codes: tuple[str, ...]
    any_ambiguous: bool
    band: str
    all_verified: bool


@dataclass(frozen=True)
class DecisionOutcome:
    outcome: str | None  # APPROVED, REJECTED, MANUAL_REVIEW, or None to stay CLASSIFIED
    reason_codes: tuple[str, ...]


def decide(inputs: DecisionInputs) -> DecisionOutcome:
    """Apply steps 1 to 6 in order. Manual-review reasons from steps 2 to 4 are all reported."""
    if not inputs.eligible:
        return DecisionOutcome(State.REJECTED.value, (AGE_BELOW_MINIMUM,))
    review = list(inputs.hit_reason_codes)
    if inputs.any_ambiguous:
        review.append(AMBIGUOUS_CLASSIFICATION)
    if inputs.band in BAND_REASONS:
        review.append(BAND_REASONS[inputs.band])
    if review:
        return DecisionOutcome(State.MANUAL_REVIEW.value, tuple(review))
    if inputs.all_verified:
        return DecisionOutcome(State.APPROVED.value, ())
    return DecisionOutcome(None, ())


def _invalid(field: str, message: str) -> ValidationError:
    return ValidationError(f"{field} {message}", {"fields": {field: message}})


def _check_comment(comment: str | None) -> str:
    text = (comment or "").strip()
    if not COMMENT_MIN <= len(text) <= COMMENT_MAX:
        raise _invalid("comment", f"must be {COMMENT_MIN} to {COMMENT_MAX} characters")
    return text


def _check_override_reason(reason_code: str | None) -> None:
    if reason_code not in OVERRIDE_REASON_CODES:
        raise _invalid("reason_code", "must be one of " + ", ".join(OVERRIDE_REASON_CODES))


def validate_override(decision: str, reason_code: str | None, comment: str | None) -> str:
    """Return the target state for a compliance override."""
    if decision not in OVERRIDE_DECISIONS:
        raise _invalid("decision", "must be APPROVE or REJECT")
    _check_override_reason(reason_code)
    _check_comment(comment)
    return OVERRIDE_DECISIONS[decision].value


def validate_band_override(risk_band: str, reason_code: str | None, comment: str | None) -> None:
    if risk_band not in BANDS:
        raise _invalid("risk_band", "must be one of " + ", ".join(BANDS))
    _check_override_reason(reason_code)
    _check_comment(comment)


def validate_document_review(decision: str, reason_code: str | None) -> str | None:
    """Return the stored reason code: required for REJECTED, dropped for VERIFIED."""
    if decision not in DOCUMENT_REVIEW_DECISIONS:
        raise _invalid("decision", "must be VERIFIED or REJECTED")
    if decision == "VERIFIED":
        return None
    if reason_code not in DOCUMENT_REJECTION_REASONS:
        raise _invalid("reason_code", "must be one of " + ", ".join(DOCUMENT_REJECTION_REASONS))
    return reason_code


def validate_query(message: str | None) -> str:
    text = (message or "").strip()
    if not 1 <= len(text) <= QUERY_MAX:
        raise _invalid("message", f"must be 1 to {QUERY_MAX} characters")
    return text
