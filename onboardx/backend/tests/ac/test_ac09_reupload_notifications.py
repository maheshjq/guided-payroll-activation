"""AC-09 re-upload without restart, and the notification outbox."""

import pytest


@pytest.mark.ac("AC-09")
def test_ac09_1_reupload_after_rejection_keeps_case_and_state(api):
    lead = api.submitted()
    case = api.case(lead)
    address = next(c for c in case["checklist"] if c["item"] == "ADDRESS_PROOF")
    rejected = api.review(address["latest_document_id"], "REJECTED", "DOC_ILLEGIBLE").json()
    assert rejected["state"] == "CLASSIFIED"
    resp = api.upload(lead, "ADDRESS_PROOF", "utility_bill.pdf")
    assert resp.status_code == 201
    new_doc = resp.json()
    after = api.case(lead)
    assert after["case_id"] == lead["case_id"]
    assert after["state"] == "CLASSIFIED"
    latest = next(c for c in after["checklist"] if c["item"] == "ADDRESS_PROOF")
    assert latest["latest_document_id"] == new_doc["document_id"]
    assert new_doc["status"] == "UPLOADED"
    old = next(d for d in after["documents"] if d["document_id"] == address["latest_document_id"])
    assert old["status"] == "REJECTED" and old["rejection_reason"] == "DOC_ILLEGIBLE"
    # The case continues: verifying everything now approves it.
    final = api.verify_all(lead)
    assert final["state"] == "APPROVED"


@pytest.mark.ac("AC-09")
def test_ac09_2_each_transition_notifies_on_each_channel(api, client):
    lead = api.submitted()
    api.verify_all(lead)
    notes = client.get(f"/api/cases/{lead['case_id']}/notifications",
                       headers=api.bearer(lead["prospect_token"])).json()
    changed = [(n["channel"], n["state"]) for n in notes if n["template"] == "CASE_STATE_CHANGED"]
    assert len(changed) == 8
    for state in ("DOCS_SUBMITTED", "SCREENED", "CLASSIFIED", "APPROVED"):
        assert ("EMAIL", state) in changed and ("SMS", state) in changed
    assert set(notes[0]) == {"channel", "template", "state", "created_at"}


@pytest.mark.ac("AC-09")
def test_ac09_3_document_rejection_notifies_prospect(api):
    lead = api.submitted()
    doc_id = api.case(lead)["checklist"][0]["latest_document_id"]
    api.review(doc_id, "REJECTED", "DOC_EXPIRED")
    assert api.count(
        "SELECT COUNT(*) FROM notifications WHERE case_id = ? AND template = 'DOCUMENT_REJECTED'", lead["case_id"]
    ) == 2


@pytest.mark.ac("AC-09")
def test_ac09_notifications_are_case_scoped(api, client):
    mine, other = api.lead(), api.lead()
    resp = client.get(f"/api/cases/{other['case_id']}/notifications", headers=api.bearer(mine["prospect_token"]))
    assert resp.status_code == 403
    staff = client.get(f"/api/cases/{other['case_id']}/notifications", headers=api.staff("analyst"))
    assert staff.status_code == 200 and staff.json() == []
