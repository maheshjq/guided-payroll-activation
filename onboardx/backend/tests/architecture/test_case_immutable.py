"""NFR-08 and AC-04 at the storage boundary: lifecycle edges only; terminal cases frozen."""

import sqlite3

import pytest

from onboardx.domain.errors import CaseImmutableError, InvalidOnboardingStateException

AT = "2026-06-01T10:00:00Z"


def drive(repos, case_id, *states):
    for state in states:
        repos.cases.update_state(case_id, state, AT)


@pytest.mark.ac("AC-04")
def test_ac04_sql_refuses_an_edge_outside_the_lifecycle(conn, make_case):
    case_id = make_case()
    with pytest.raises(sqlite3.DatabaseError, match="INVALID_ONBOARDING_STATE"):
        conn.execute("UPDATE cases SET state = 'APPROVED' WHERE case_id = ?", (case_id,))


@pytest.mark.ac("AC-08")
def test_ac08_approved_case_cannot_be_modified_in_sql(conn, repos, make_case):
    case_id = make_case()
    drive(repos, case_id, "DOCS_SUBMITTED", "SCREENED", "CLASSIFIED", "APPROVED")
    for sql in (
        "UPDATE cases SET state = 'REJECTED' WHERE case_id = ?",
        "UPDATE cases SET updated_at = 'x' WHERE case_id = ?",
        "DELETE FROM cases WHERE case_id = ?",
    ):
        with pytest.raises(sqlite3.DatabaseError):
            conn.execute(sql, (case_id,))


def test_arch_repository_translates_storage_refusals(repos, make_case):
    case_id = make_case()
    with pytest.raises(InvalidOnboardingStateException):
        repos.cases.update_state(case_id, "APPROVED", AT)
    drive(repos, case_id, "DOCS_SUBMITTED", "SCREENED", "CLASSIFIED", "REJECTED")
    with pytest.raises(CaseImmutableError):
        repos.cases.update_state(case_id, "APPROVED", AT)


def test_arch_identity_fields_are_immutable(conn, make_case):
    case_id = make_case()
    with pytest.raises(sqlite3.DatabaseError, match="CASE_IMMUTABLE"):
        conn.execute("UPDATE cases SET full_name = 'Someone Else' WHERE case_id = ?", (case_id,))


def test_one_account_per_case(repos, make_case):
    case_id = make_case()
    number = repos.accounts.create(case_id, "SAVINGS", AT)
    assert number == "OBXA0000000001"
    with pytest.raises(sqlite3.IntegrityError):
        repos.accounts.create(case_id, "SAVINGS", AT)
