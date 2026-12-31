"""Domain error codes match the API contract envelope codes."""

from onboardx.domain import errors


def test_error_codes_match_contract():
    assert errors.UnauthenticatedError("x").code == "UNAUTHENTICATED"
    assert errors.ForbiddenError("x").code == "FORBIDDEN"
    assert errors.NotFoundError("x").code == "NOT_FOUND"
    assert errors.InvalidOnboardingStateException("x").code == "INVALID_ONBOARDING_STATE"
    assert errors.PublishedRuleImmutableError("x").code == "RULE_VERSION_IMMUTABLE"
    assert errors.CaseImmutableError("x").code == "CASE_IMMUTABLE"
    assert errors.ValidationError("x").code == "VALIDATION_ERROR"


def test_checklist_incomplete_carries_missing_items():
    err = errors.ChecklistIncompleteError(["PHOTOGRAPH"])
    assert err.code == "CHECKLIST_INCOMPLETE"
    assert err.details == {"missing_items": ["PHOTOGRAPH"]}
    assert isinstance(err, errors.OnboardXError)
    assert "PHOTOGRAPH" in err.message


def test_details_default_to_empty_dict():
    assert errors.NotFoundError("missing").details == {}
    assert str(errors.NotFoundError("missing")) == "missing"


def test_validation_error_for_fields_builds_details():
    err = errors.ValidationError.for_fields({"email": "bad"})
    assert err.details == {"fields": {"email": "bad"}}
    assert "email" in err.message
