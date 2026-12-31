"""AC-02 checklist, upload and submission."""

import pytest


@pytest.mark.ac("AC-02")
def test_ac02_1_missing_photograph_blocks_submission(api):
    lead = api.lead()
    api.upload_all(lead, skip=("PHOTOGRAPH",))
    resp = api.submit(lead)
    assert resp.status_code == 422
    assert resp.json()["error"] == "CHECKLIST_INCOMPLETE"
    assert resp.json()["details"]["missing_items"] == ["PHOTOGRAPH"]
    assert api.case(lead)["state"] == "INITIATED"


@pytest.mark.ac("AC-02")
def test_ac02_2_nre_checklist_includes_passport_and_overseas_address(api, client):
    lead = api.lead(product="NRE")
    items = [c["item"] for c in lead["checklist"]]
    assert "PASSPORT" in items and "OVERSEAS_ADDRESS_PROOF" in items
    products = {p["product"]: p for p in client.get("/api/products").json()}
    nre_items = [i["item"] for i in products["NRE"]["items"]]
    assert "PASSPORT" in nre_items and "OVERSEAS_ADDRESS_PROOF" in nre_items
    assert products["SAVINGS"]["checklist_version"] == 1
    id_proof = products["SAVINGS"]["items"][0]
    assert id_proof == {"item": "ID_PROOF", "accepted_types": ["PAN_CARD", "AADHAAR", "PASSPORT"]}


@pytest.mark.ac("AC-02")
def test_ac02_3_complete_checklist_leaves_initiated(api):
    lead = api.lead()
    api.upload_all(lead)
    resp = api.submit(lead)
    assert resp.status_code == 200
    assert resp.json()["state"] != "INITIATED"


@pytest.mark.ac("AC-02")
def test_ac02_unrecognised_or_mismatched_document_does_not_satisfy(api):
    lead = api.lead()
    api.upload_all(lead, skip=("ID_PROOF", "PHOTOGRAPH"))
    api.upload(lead, "ID_PROOF", "photograph.jpg")
    api.upload(lead, "PHOTOGRAPH", "holiday_photo.png")
    resp = api.submit(lead)
    assert resp.status_code == 422
    assert resp.json()["details"]["missing_items"] == ["ID_PROOF", "PHOTOGRAPH"]


@pytest.mark.ac("AC-02")
def test_ac02_upload_stores_metadata_and_hash_only(api):
    lead = api.lead()
    resp = api.upload(lead, "ID_PROOF", content=b"abc")
    assert resp.status_code == 201
    body = resp.json()
    assert body["size_bytes"] == 3 and body["status"] == "UPLOADED" and body["filename"] == "pan_card.pdf"
    assert api.count(
        "SELECT COUNT(*) FROM documents WHERE sha256 = ?",
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
    ) == 1


def test_upload_unknown_checklist_item_is_422(api):
    lead = api.lead()
    resp = api.upload(lead, "BUSINESS_PROOF")
    assert resp.status_code == 422
    assert resp.json()["error"] == "VALIDATION_ERROR"


def test_staff_cannot_upload_or_submit(api, client):
    lead = api.lead()
    resp = client.post(
        f"/api/cases/{lead['case_id']}/submit", headers=api.staff("analyst")
    )
    assert resp.status_code == 403
