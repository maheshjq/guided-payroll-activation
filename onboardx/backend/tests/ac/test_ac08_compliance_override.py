"""AC-08 compliance officer override, queue and risk-band override."""

import sqlite3

import pytest


def review_case(api, **lead):
    lead = api.submitted(full_name="Viktor Andrel Kasimov", **lead)
    assert lead["case"]["state"] == "MANUAL_REVIEW"
    return lead


@pytest.mark.ac("AC-08")
def test_ac08_1_officer_approval_creates_account_and_one_audit_record(api):
    lead = review_case(api)
    resp = api.override(lead["case_id"])
    assert resp.status_code == 200, resp.text
    case = resp.json()
    assert case["state"] == "APPROVED"
    assert case["account"]["account_number"].startswith("OBXA")
    assert case["decision"]["actor"] == "compliance"
    assert case["decision"]["reason_codes"] == ["CLEARED_FALSE_POSITIVE"]
    with api.db() as conn:
        rows = conn.execute("SELECT actor, reason_code, from_state, to_state FROM overrides").fetchall()
    assert rows == [("compliance", "CLEARED_FALSE_POSITIVE", "MANUAL_REVIEW", "APPROVED")]


@pytest.mark.ac("AC-08")
def test_ac08_2_analyst_override_is_403_and_nothing_recorded(api):
    lead = review_case(api)
    resp = api.override(lead["case_id"], who="analyst")
    assert resp.status_code == 403
    assert resp.json()["error"] == "FORBIDDEN"
    assert api.count("SELECT COUNT(*) FROM overrides") == 0
    assert api.case(lead)["state"] == "MANUAL_REVIEW"
    assert api.override(lead["case_id"], who="admin").status_code == 403


@pytest.mark.ac("AC-08")
def test_ac08_2_prospect_cannot_override(api, client):
    lead = review_case(api)
    resp = client.post(f"/api/compliance/cases/{lead['case_id']}/override",
                       json={"decision": "APPROVE", "reason_code": "CLEARED_FALSE_POSITIVE", "comment": "x" * 12},
                       headers=api.bearer(lead["prospect_token"]))
    assert resp.status_code == 403


@pytest.mark.ac("AC-08")
def test_ac08_3_override_on_approved_case_is_409(api):
    lead = api.submitted()
    api.verify_all(lead)
    resp = api.override(lead["case_id"])
    assert resp.status_code == 409
    assert resp.json()["error"] == "INVALID_ONBOARDING_STATE"
    band = api.band_override(lead["case_id"], "HIGH")
    assert band.status_code == 409
    assert band.json()["error"] == "CASE_IMMUTABLE"
    assert api.count("SELECT COUNT(*) FROM overrides") == 0
    assert api.count("SELECT COUNT(*) FROM risk_band_overrides") == 0


@pytest.mark.ac("AC-08")
def test_ac08_3_override_on_classified_case_is_409(api):
    lead = api.submitted()
    assert api.override(lead["case_id"]).status_code == 409


@pytest.mark.ac("AC-08")
def test_ac08_4_override_record_cannot_be_updated_or_deleted(api):
    lead = review_case(api)
    api.override(lead["case_id"], decision="REJECT", reason_code="CONFIRMED_WATCHLIST_MATCH")
    with api.db() as conn:
        with pytest.raises(sqlite3.DatabaseError):
            conn.execute("UPDATE overrides SET reason_code = 'CLEARED_FALSE_POSITIVE'")
        with pytest.raises(sqlite3.DatabaseError):
            conn.execute("DELETE FROM overrides")
        with pytest.raises(sqlite3.DatabaseError):
            conn.execute("UPDATE decisions SET outcome = 'APPROVED'")


@pytest.mark.ac("AC-08")
def test_ac08_override_validation_errors(api):
    lead = review_case(api)
    assert api.override(lead["case_id"], comment="short").status_code == 422
    assert api.override(lead["case_id"], reason_code="BECAUSE").status_code == 422
    assert api.override(lead["case_id"], decision="MAYBE").status_code == 422
    assert api.count("SELECT COUNT(*) FROM overrides") == 0


@pytest.mark.ac("AC-08")
def test_ac08_queue_lists_manual_review_cases_oldest_first(api, client):
    first = review_case(api)
    api.clock.advance(60)
    second = api.submitted(full_name="Amara Okonjo Bell")
    api.submitted()  # CLASSIFIED, not in queue
    queue = client.get("/api/compliance/queue", headers=api.staff("compliance")).json()
    assert [q["case_id"] for q in queue] == [first["case_id"], second["case_id"]]
    assert queue[0]["reason_codes"] == ["AML_WATCHLIST_HIT"]
    assert queue[1]["reason_codes"] == ["PEP_MATCH"]
    assert queue[0]["risk_band"] == "LOW"
    assert queue[0]["entered_review_at"] == "2026-06-01T09:00:00Z"
    assert client.get("/api/compliance/queue", headers=api.staff("analyst")).status_code == 403


@pytest.mark.ac("AC-06")
def test_ac06_band_override_records_audit_and_reruns_decision(api):
    lead = api.submitted()
    resp = api.band_override(lead["case_id"], "HIGH")
    assert resp.status_code == 200, resp.text
    case = resp.json()
    assert case["risk"]["band"] == "HIGH"
    assert case["state"] == "MANUAL_REVIEW"
    assert "RISK_BAND_HIGH" in case["decision"]["reason_codes"]
    with api.db() as conn:
        rows = conn.execute("SELECT actor, previous_band, new_band, reason_code FROM risk_band_overrides").fetchall()
    assert rows == [("compliance", "LOW", "HIGH", "RISK_ACCEPTED_EDD")]
    # The recorded classification is untouched; only the current band changed.
    assert api.count("SELECT COUNT(*) FROM risk_classifications WHERE band = 'LOW'") == 1


@pytest.mark.ac("AC-06")
def test_ac06_band_override_role_and_state_rules(api):
    lead = api.submitted()
    assert api.band_override(lead["case_id"], "HIGH", who="analyst").status_code == 403
    assert api.band_override(lead["case_id"], "EXTREME").status_code == 422
    fresh = api.lead()
    no_band = api.band_override(fresh["case_id"], "LOW")
    assert no_band.status_code == 409
    assert no_band.json()["error"] == "INVALID_ONBOARDING_STATE"
    assert api.count("SELECT COUNT(*) FROM risk_band_overrides") == 0


def test_band_override_in_manual_review_keeps_state(api):
    lead = api.submitted(date_of_birth="2004-01-15", income_band="BELOW_3L",
                         occupation_category="SELF_EMPLOYED", geography="DOMESTIC_NON_METRO")
    case = api.band_override(lead["case_id"], "LOW").json()
    assert case["risk"]["band"] == "LOW"
    assert case["state"] == "MANUAL_REVIEW"
