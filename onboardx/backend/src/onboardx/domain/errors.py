"""Domain errors. Each carries a stable code used by the API error envelope."""

from typing import Any


class OnboardXError(Exception):
    """Base class for every OnboardX business error."""

    code = "ERROR"

    def __init__(self, message: str, details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.details: dict[str, Any] = dict(details or {})


class UnauthenticatedError(OnboardXError):
    code = "UNAUTHENTICATED"


class ForbiddenError(OnboardXError):
    code = "FORBIDDEN"


class NotFoundError(OnboardXError):
    code = "NOT_FOUND"


class InvalidOnboardingStateException(OnboardXError):
    code = "INVALID_ONBOARDING_STATE"


class PublishedRuleImmutableError(OnboardXError):
    code = "RULE_VERSION_IMMUTABLE"


class CaseImmutableError(OnboardXError):
    code = "CASE_IMMUTABLE"


class ValidationError(OnboardXError):
    code = "VALIDATION_ERROR"

    @classmethod
    def for_fields(cls, fields: dict[str, str], message: str | None = None) -> "ValidationError":
        """Build the error with the standard `details.fields` mapping."""
        return cls(message or "Invalid " + ", ".join(fields), {"fields": dict(fields)})


class ChecklistIncompleteError(OnboardXError):
    code = "CHECKLIST_INCOMPLETE"

    def __init__(self, missing_items: list[str]) -> None:
        super().__init__(
            "Checklist incomplete: " + ", ".join(missing_items),
            {"missing_items": list(missing_items)},
        )
