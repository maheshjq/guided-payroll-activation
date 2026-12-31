"""Onboarding case lifecycle (AC-04). Any edge not listed here is invalid."""

from enum import StrEnum

from onboardx.domain.errors import InvalidOnboardingStateException


class State(StrEnum):
    INITIATED = "INITIATED"
    DOCS_SUBMITTED = "DOCS_SUBMITTED"
    SCREENED = "SCREENED"
    CLASSIFIED = "CLASSIFIED"
    MANUAL_REVIEW = "MANUAL_REVIEW"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


ALLOWED_TRANSITIONS: dict[State, frozenset[State]] = {
    State.INITIATED: frozenset({State.DOCS_SUBMITTED}),
    State.DOCS_SUBMITTED: frozenset({State.SCREENED}),
    State.SCREENED: frozenset({State.CLASSIFIED}),
    State.CLASSIFIED: frozenset({State.APPROVED, State.MANUAL_REVIEW, State.REJECTED}),
    State.MANUAL_REVIEW: frozenset({State.APPROVED, State.REJECTED}),
    State.APPROVED: frozenset(),
    State.REJECTED: frozenset(),
}

TERMINAL_STATES = frozenset({State.APPROVED, State.REJECTED})


def is_terminal(state: str) -> bool:
    return State(state) in TERMINAL_STATES


def can_transition(source: str, target: str) -> bool:
    return State(target) in ALLOWED_TRANSITIONS[State(source)]


def assert_transition(source: str, target: str) -> None:
    if not can_transition(source, target):
        raise InvalidOnboardingStateException(
            f"Transition {source} -> {target} is not allowed",
            {"from": State(source).value, "to": State(target).value},
        )
