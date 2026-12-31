"""AC-01 lead capture."""

import re

import pytest

from tests.ac.conftest import LOW_RISK_LEAD


@pytest.mark.ac("AC-01")
def test_ac01_1_valid_savings_lead_creates_initiated_case_with_checklist(api):
    body = api.lead()
    assert re.fullmatch(r"OBX-\d{6}", body["case_id"])
    assert body["state"] == "INITIATED"
    assert [c["item"] for c in body["checklist"]] == ["ID_PROOF", "ADDRESS_PROOF", "PHOTOGRAPH"]
    assert body["prospect_token"]
    case = api.case(body)
    assert case["timeline"][0]["event"] == "CASE_CREATED"
    assert case["prospect"]["full_name"] == "Asha Test Kumar"


@pytest.mark.ac("AC-01")
def test_ac01_2_two_registrations_get_different_case_ids(api):
    assert api.lead()["case_id"] != api.lead()["case_id"]


@pytest.mark.ac("AC-01")
def test_ac01_3_unknown_product_returns_422_and_creates_no_case(api, client):
    resp = client.post("/api/leads", json={**LOW_RISK_LEAD, "product": "GOLD"})
    assert resp.status_code == 422
    assert resp.json()["error"] == "VALIDATION_ERROR"
    assert "product" in resp.json()["details"]["fields"]
    assert api.count("SELECT COUNT(*) FROM cases") == 0


@pytest.mark.ac("AC-01")
def test_ac01_3_malformed_body_uses_error_envelope(client, api):
    resp = client.post("/api/leads", json={"full_name": 5})
    assert resp.status_code == 422
    assert resp.json()["error"] == "VALIDATION_ERROR"
    assert api.count("SELECT COUNT(*) FROM cases") == 0


@pytest.mark.ac("AC-01")
def test_ac01_4_prospect_token_reads_only_own_case(api, client):
    mine, other = api.lead(), api.lead()
    assert client.get(f"/api/cases/{mine['case_id']}", headers=api.bearer(mine["prospect_token"])).status_code == 200
    resp = client.get(f"/api/cases/{other['case_id']}", headers=api.bearer(mine["prospect_token"]))
    assert resp.status_code == 403
    assert resp.json()["error"] == "FORBIDDEN"


@pytest.mark.ac("AC-01")
def test_ac01_4_missing_or_invalid_token_is_401(api, client):
    lead = api.lead()
    assert client.get(f"/api/cases/{lead['case_id']}").json()["error"] == "UNAUTHENTICATED"
    resp = client.get(f"/api/cases/{lead['case_id']}", headers=api.bearer("not-a-token"))
    assert resp.status_code == 401


def test_staff_can_read_any_case_and_unknown_case_is_404(api, client):
    lead = api.lead()
    resp = client.get(f"/api/cases/{lead['case_id']}", headers=api.staff("analyst"))
    assert resp.status_code == 200
    assert resp.json()["prospect"]["email"] == "asha.test@example.test"
    missing = client.get("/api/cases/OBX-999999", headers=api.staff("analyst"))
    assert missing.status_code == 404 and missing.json()["error"] == "NOT_FOUND"
