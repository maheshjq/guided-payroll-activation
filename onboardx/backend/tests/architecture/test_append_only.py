"""NFR-02: append-only tables refuse UPDATE and DELETE, and their repositories are insert-only."""

import inspect
import sqlite3

import pytest

from onboardx import repositories as repo_pkg

AT = "2026-06-01T10:00:00Z"

APPEND_ONLY_TABLES = [
    "documents", "document_reviews", "screening_results", "risk_classifications", "decisions",
    "overrides", "risk_band_overrides", "accounts", "notifications", "queries", "timeline_events",
    "watchlist_entries", "checklist_versions", "checklist_items",
]


@pytest.fixture
def populated(repos, make_case):
    case_id = make_case()
    doc_id = repos.documents.insert(case_id, "ID_PROOF", "pan_card.pdf", 10, "ab" * 32, "PAN_CARD", True, 9800, [], AT)
    repos.reviews.insert(doc_id, "REJECTED", "DOC_ILLEGIBLE", "analyst", AT)
    repos.screenings.insert(case_id, 5, [], AT)
    repos.risk.insert(case_id, "RISK-v1", 30, {"age": 5}, 25, "LOW", AT)
    repos.decisions.insert(case_id, "MANUAL_REVIEW", ["PEP_MATCH"], "RISK-v1", "system", AT)
    repos.overrides.insert(case_id, "compliance", "APPROVE", "MANUAL_REVIEW", "APPROVED", "CLEARED_FALSE_POSITIVE",
                           "Checked by officer", AT)
    repos.band_overrides.insert(case_id, "compliance", "LOW", "HIGH", "RISK_ACCEPTED_EDD", "Adverse media noted", AT)
    repos.accounts.create(case_id, "SAVINGS", AT)
    repos.notifications.insert(case_id, "EMAIL", "CASE_STATE_CHANGED", "INITIATED", AT)
    repos.queries.insert(case_id, "analyst", "Please resend", AT)
    repos.timeline.insert(case_id, "NOTE", None, None, "analyst", None, AT)
    return case_id


@pytest.mark.ac("AC-05")
@pytest.mark.parametrize("table", APPEND_ONLY_TABLES)
def test_ac05_ac08_append_only_tables_refuse_update_and_delete(conn, populated, table):
    assert conn.execute(f"SELECT count(*) FROM {table}").fetchone()[0] >= 1
    column = conn.execute(f"SELECT name FROM pragma_table_info('{table}') LIMIT 1").fetchone()[0]
    with pytest.raises(sqlite3.DatabaseError, match="APPEND_ONLY"):
        conn.execute(f"UPDATE {table} SET {column} = {column}")
    with pytest.raises(sqlite3.DatabaseError, match="APPEND_ONLY"):
        conn.execute(f"DELETE FROM {table}")


def test_arch_every_table_except_mutable_ones_has_append_only_triggers(conn):
    mutable = {"users", "staff_sessions", "prospect_tokens", "rule_versions", "cases", "sqlite_sequence"}
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    triggers = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'trigger'")}
    for table in tables - mutable:
        assert f"{table}_no_update" in triggers, table
        assert f"{table}_no_delete" in triggers, table


def test_arch_insert_only_repositories_expose_no_update_or_delete_methods():
    insert_only = [
        repo_pkg.documents.DocumentRepository, repo_pkg.documents.DocumentReviewRepository,
        repo_pkg.screening.ScreeningRepository, repo_pkg.risk.RiskClassificationRepository,
        repo_pkg.risk.BandOverrideRepository, repo_pkg.decisions.DecisionRepository,
        repo_pkg.decisions.OverrideRepository, repo_pkg.accounts.AccountRepository,
        repo_pkg.notifications.NotificationRepository, repo_pkg.timeline.TimelineRepository,
        repo_pkg.timeline.QueryRepository, repo_pkg.reference.WatchlistRepository,
        repo_pkg.reference.ChecklistRepository,
    ]
    for cls in insert_only:
        names = [n for n, _ in inspect.getmembers(cls, inspect.isfunction)]
        assert not [n for n in names if n.startswith(("update", "delete", "set_", "remove"))], cls.__name__
