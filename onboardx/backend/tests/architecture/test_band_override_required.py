"""NFR-08: a risk-band change without an override audit record is impossible."""

import sqlite3

import pytest

AT = "2026-06-01T10:00:00Z"


@pytest.fixture
def classified_low(repos, make_case):
    case_id = make_case()
    repos.risk.insert(case_id, "RISK-v1", 30, {"age": 5}, 25, "LOW", AT)
    repos.cases.set_risk_band(case_id, "LOW", AT)
    return case_id


def test_arch_initial_band_must_match_classification(repos, make_case):
    case_id = make_case()
    with pytest.raises(sqlite3.DatabaseError, match="BAND_OVERRIDE_REQUIRED"):
        repos.cases.set_risk_band(case_id, "HIGH", AT)


@pytest.mark.ac("AC-06")
def test_ac06_band_change_without_override_record_is_refused(conn, classified_low):
    with pytest.raises(sqlite3.DatabaseError, match="BAND_OVERRIDE_REQUIRED"):
        conn.execute("UPDATE cases SET risk_band = 'HIGH' WHERE case_id = ?", (classified_low,))
    assert conn.execute("SELECT risk_band FROM cases WHERE case_id = ?", (classified_low,)).fetchone()[0] == "LOW"


def test_arch_band_change_succeeds_only_with_matching_latest_override(repos, conn, classified_low):
    repos.band_overrides.insert(classified_low, "compliance", "LOW", "HIGH", "RISK_ACCEPTED_EDD", "Adverse media", AT)
    repos.cases.set_risk_band(classified_low, "HIGH", AT)
    assert repos.cases.get(classified_low)["risk_band"] == "HIGH"
    # The same override cannot be reused for a further change.
    with pytest.raises(sqlite3.DatabaseError, match="BAND_OVERRIDE_REQUIRED"):
        repos.cases.set_risk_band(classified_low, "MEDIUM", AT)


def test_arch_risk_classification_is_recorded_once_per_case(repos, classified_low):
    with pytest.raises(sqlite3.IntegrityError):
        repos.risk.insert(classified_low, "RISK-v1", 30, {"age": 5}, 70, "HIGH", AT)


def test_arch_override_audit_row_requires_reason_and_comment(conn, classified_low):
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute(
            "INSERT INTO risk_band_overrides (case_id, actor, previous_band, new_band, reason_code, comment, created_at)"
            " VALUES (?, 'x', 'LOW', 'HIGH', 'R', 'short', ?)",
            (classified_low, AT),
        )
