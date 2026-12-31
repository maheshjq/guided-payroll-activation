"""AC-07 automatic approval and account creation."""

import re

import pytest


@pytest.mark.ac("AC-07")
def test_ac07_1_low_no_hit_case_is_approved_after_last_verification(api):
    lead = api.submitted()
    case = api.case(lead)
    first, *rest = [c["latest_document_id"] for c in case["checklist"]]
    after_first = api.review(first).json()
    assert after_first["state"] == "CLASSIFIED"
    assert after_first["account"] is None
    for doc_id in rest:
        final = api.review(doc_id).json()
    assert final["state"] == "APPROVED"
    assert final["decision"]["outcome"] == "APPROVED"
    assert final["decision"]["actor"] == "system"
    assert final["account"] is not None


@pytest.mark.ac("AC-07")
def test_ac07_2_exactly_one_account_with_expected_format(api):
    lead = api.submitted()
    case = api.verify_all(lead)
    assert re.fullmatch(r"OBXA\d{10}", case["account"]["account_number"])
    assert api.count("SELECT COUNT(*) FROM accounts WHERE case_id = ?", lead["case_id"]) == 1
    # The prospect sees the account number on their own case.
    assert api.case(lead)["account"]["account_number"] == case["account"]["account_number"]


@pytest.mark.ac("AC-07")
def test_ac07_rejected_document_holds_approval(api):
    lead = api.submitted()
    case = api.case(lead)
    ids = [c["latest_document_id"] for c in case["checklist"]]
    api.review(ids[0], "REJECTED", "DOC_ILLEGIBLE")
    for doc_id in ids[1:]:
        result = api.review(doc_id).json()
    assert result["state"] == "CLASSIFIED"


def test_review_requires_reason_and_latest_unreviewed_document(api):
    lead = api.submitted()
    doc_id = api.case(lead)["checklist"][0]["latest_document_id"]
    missing = api.review(doc_id, "REJECTED", None)
    assert missing.status_code == 422
    assert api.review(doc_id).status_code == 200
    assert api.review(doc_id).status_code == 409
    assert api.review(9999).status_code == 404


def test_prospect_and_compliance_cannot_review(api, client):
    lead = api.submitted()
    doc_id = api.case(lead)["checklist"][0]["latest_document_id"]
    resp = client.post(f"/api/analyst/documents/{doc_id}/review", json={"decision": "VERIFIED"},
                       headers=api.bearer(lead["prospect_token"]))
    assert resp.status_code == 403
    assert api.review(doc_id, who="compliance").status_code == 403


def test_review_on_initiated_case_is_409(api):
    lead = api.lead()
    doc = api.upload(lead, "ID_PROOF").json()
    resp = api.review(doc["document_id"])
    assert resp.status_code == 409
    assert resp.json()["error"] == "INVALID_ONBOARDING_STATE"


def test_analyst_workbench_lists_pending_documents_and_raises_queries(api, client):
    lead = api.submitted()
    api.lead()  # still INITIATED, not listed
    rows = client.get("/api/analyst/cases", headers=api.staff("analyst")).json()
    assert rows == [{"case_id": lead["case_id"], "product": "SAVINGS", "state": "CLASSIFIED",
                     "pending_documents": 3, "created_at": "2026-06-01T09:00:00Z"}]
    assert client.get("/api/analyst/cases?state=MANUAL_REVIEW", headers=api.staff("analyst")).json() == []
    resp = client.post(f"/api/analyst/cases/{lead['case_id']}/queries", json={"message": "Please confirm address"},
                       headers=api.staff("analyst"))
    assert resp.status_code == 201 and resp.json()["query_id"] >= 1
    case = api.case(lead)
    assert case["timeline"][-1]["event"] == "QUERY_RAISED"
    notes = client.get(f"/api/cases/{lead['case_id']}/notifications", headers=api.bearer(lead["prospect_token"]))
    assert {n["template"] for n in notes.json()} >= {"QUERY_RAISED"}
    too_long = client.post(f"/api/analyst/cases/{lead['case_id']}/queries", json={"message": "x" * 501},
                           headers=api.staff("analyst"))
    assert too_long.status_code == 422
