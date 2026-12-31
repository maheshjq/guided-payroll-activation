"""Lifecycle state machine (AC-04, app_spec.md section 4)."""

import pytest

from onboardx.domain.errors import InvalidOnboardingStateException
from onboardx.domain.lifecycle import (
    ALLOWED_TRANSITIONS,
    TERMINAL_STATES,
    State,
    assert_transition,
    can_transition,
    is_terminal,
)

ALLOWED = [
    (State.INITIATED, State.DOCS_SUBMITTED),
    (State.DOCS_SUBMITTED, State.SCREENED),
    (State.SCREENED, State.CLASSIFIED),
    (State.CLASSIFIED, State.APPROVED),
    (State.CLASSIFIED, State.MANUAL_REVIEW),
    (State.CLASSIFIED, State.REJECTED),
    (State.MANUAL_REVIEW, State.APPROVED),
    (State.MANUAL_REVIEW, State.REJECTED),
]

INVALID = [
    (State.INITIATED, State.APPROVED),
    (State.INITIATED, State.SCREENED),
    (State.DOCS_SUBMITTED, State.CLASSIFIED),
    (State.SCREENED, State.APPROVED),
    (State.MANUAL_REVIEW, State.CLASSIFIED),
    (State.APPROVED, State.REJECTED),
    (State.APPROVED, State.MANUAL_REVIEW),
    (State.REJECTED, State.APPROVED),
    (State.CLASSIFIED, State.INITIATED),
]


@pytest.mark.ac("AC-04")
@pytest.mark.parametrize(("source", "target"), ALLOWED)
def test_ac04_every_allowed_transition_is_accepted(source, target):
    assert can_transition(source, target)
    assert_transition(source, target)


@pytest.mark.ac("AC-04")
@pytest.mark.parametrize(("source", "target"), INVALID)
def test_ac04_invalid_transition_raises(source, target):
    assert not can_transition(source, target)
    with pytest.raises(InvalidOnboardingStateException) as exc:
        assert_transition(source, target)
    assert exc.value.code == "INVALID_ONBOARDING_STATE"
    assert exc.value.details == {"from": source.value, "to": target.value}


def test_transition_table_has_exactly_the_spec_edges():
    edges = {(s, t) for s, targets in ALLOWED_TRANSITIONS.items() for t in targets}
    assert edges == set(ALLOWED)


def test_terminal_states_have_no_outgoing_transitions():
    assert TERMINAL_STATES == {State.APPROVED, State.REJECTED}
    for state in TERMINAL_STATES:
        assert is_terminal(state)
        assert all(not can_transition(state, t) for t in State)
    assert not is_terminal(State.MANUAL_REVIEW)


def test_states_accept_plain_strings():
    assert can_transition("INITIATED", "DOCS_SUBMITTED")
    assert State("CLASSIFIED") is State.CLASSIFIED
