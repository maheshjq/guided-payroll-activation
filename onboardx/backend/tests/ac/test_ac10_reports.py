"""AC-10 reports (ADMIN only)."""

import pytest


def summary(api, client, who="admin"):
    return client.get("/api/reports/summary", headers=api.staff(who))


@pytest.mark.ac("AC-10")
def test_ac10_1_funnel_and_backlog(api, client):
    approved = api.submitted()
    api.clock.advance(1800)
    api.verify_all(approved)
    api.submitted(full_name="Viktor Andrel Kasimov")
    api.clock.advance(600)
    report = summary(api, client).json()
    assert report["funnel"]["INITIATED"] == 2
    assert report["funnel"]["APPROVED"] == 1
    assert report["funnel"]["MANUAL_REVIEW"] == 1
    assert report["manual_review_backlog"] == {"count": 1, "oldest_age_seconds": 600}
    assert report["tat_by_product"]["SAVINGS"] == {"decided_cases": 1, "avg_seconds": 1800}
    stages = {(s["from"], s["to"]): s["avg_seconds"] for s in report["avg_time_per_stage"]}
    assert stages[("CLASSIFIED", "APPROVED")] == 1800


@pytest.mark.ac("AC-10")
def test_ac10_2_policy_decline_is_a_top_rejection_reason(api, client):
    lead = api.submitted(full_name="Viktor Andrel Kasimov")
    api.override(lead["case_id"], decision="REJECT", reason_code="POLICY_DECLINE", comment="Outside risk appetite")
    report = summary(api, client).json()
    assert {"reason_code": "POLICY_DECLINE", "count": 1} in report["top_rejection_reasons"]


@pytest.mark.ac("AC-10")
@pytest.mark.parametrize("who", ["analyst", "compliance"])
def test_ac10_3_non_admin_staff_get_403(api, client, who):
    resp = summary(api, client, who)
    assert resp.status_code == 403
    assert resp.json()["error"] == "FORBIDDEN"


@pytest.mark.ac("AC-10")
def test_ac10_3_prospect_gets_403_and_anonymous_401(api, client):
    lead = api.lead()
    assert client.get("/api/reports/summary", headers=api.bearer(lead["prospect_token"])).status_code == 403
    assert client.get("/api/reports/summary").status_code == 401


@pytest.mark.ac("AC-10")
def test_ac10_4_lead_initiated_73_hours_ago_is_dropped(api, client):
    api.lead()
    api.clock.advance(73 * 3600)
    api.lead()
    assert summary(api, client).json()["dropped_leads"] == 1
