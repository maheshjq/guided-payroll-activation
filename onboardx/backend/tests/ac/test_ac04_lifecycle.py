"""AC-04 lifecycle through the API."""

import pytest


@pytest.mark.ac("AC-04")
def test_ac04_submission_walks_the_lifecycle_in_order(api):
    lead = api.submitted()
    transitions = [(e["from"], e["to"]) for e in lead["case"]["timeline"] if e["event"] == "STATE_CHANGED"]
    assert transitions == [
        ("INITIATED", "DOCS_SUBMITTED"), ("DOCS_SUBMITTED", "SCREENED"), ("SCREENED", "CLASSIFIED"),
    ]
    assert lead["case"]["state"] == "CLASSIFIED"


@pytest.mark.ac("AC-04")
def test_ac04_second_submit_is_409_invalid_state(api):
    lead = api.submitted()
    resp = api.submit(lead)
    assert resp.status_code == 409
    assert resp.json()["error"] == "INVALID_ONBOARDING_STATE"


@pytest.mark.ac("AC-04")
def test_ac04_approved_case_rejects_further_uploads(api):
    lead = api.submitted()
    api.verify_all(lead)
    resp = api.upload(lead, "ID_PROOF")
    assert resp.status_code == 409
    assert resp.json()["error"] == "CASE_IMMUTABLE"


@pytest.mark.ac("AC-04")
def test_ac04_under_18_is_rejected(api):
    lead = api.submitted(date_of_birth="2010-03-01")
    assert lead["case"]["state"] == "REJECTED"
    assert lead["case"]["decision"]["reason_codes"] == ["AGE_BELOW_MINIMUM"]
    assert lead["case"]["decision"]["actor"] == "system"


@pytest.mark.ac("AC-04")
def test_ac04_reupload_of_clean_document_after_submission_is_409(api):
    lead = api.submitted()
    resp = api.upload(lead, "PHOTOGRAPH")
    assert resp.status_code == 409
    assert resp.json()["error"] == "INVALID_ONBOARDING_STATE"
