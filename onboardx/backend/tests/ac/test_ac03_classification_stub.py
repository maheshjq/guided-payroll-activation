"""AC-03 classification stub through the upload endpoint."""

import pytest


@pytest.mark.ac("AC-03")
def test_ac03_1_pan_card_is_recognised(api):
    body = api.upload(api.lead(), "ID_PROOF", "pan_card.pdf").json()
    assert (body["document_type"], body["recognised"], body["confidence_bp"], body["flags"]) == (
        "PAN_CARD", True, 9800, [])


@pytest.mark.ac("AC-03")
def test_ac03_2_unknown_file_is_unrecognised(api):
    body = api.upload(api.lead(), "PHOTOGRAPH", "holiday_photo.png").json()
    assert body["document_type"] == "UNRECOGNISED"
    assert body["recognised"] is False
    assert body["flags"] == ["UNRECOGNISED_DOCUMENT"]


@pytest.mark.ac("AC-03")
def test_ac03_3_photograph_as_id_proof_is_mismatch(api):
    body = api.upload(api.lead(), "ID_PROOF", "photograph.jpg").json()
    assert body["flags"] == ["DOCUMENT_TYPE_MISMATCH"]


@pytest.mark.ac("AC-03")
def test_ac03_4_blurry_aadhaar_is_ambiguous_and_sends_case_to_review(api):
    lead = api.lead()
    body = api.upload(lead, "ID_PROOF", "blurry_aadhaar.jpg").json()
    assert body["flags"] == ["AMBIGUOUS_CLASSIFICATION"]
    api.upload_all(lead, skip=("ID_PROOF",))
    case = api.submit(lead).json()
    assert case["state"] == "MANUAL_REVIEW"
    assert "AMBIGUOUS_CLASSIFICATION" in case["decision"]["reason_codes"]
