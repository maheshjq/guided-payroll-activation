"""AC-06 risk classification and rule versions."""

import pytest

V1_POINTS = None


def risk_of(api, **lead):
    return api.submitted(**lead)["case"]


@pytest.mark.ac("AC-06")
def test_ac06_1_score_25_low(api):
    case = risk_of(api, date_of_birth="1996-01-15", income_band="3L_TO_10L",
                   occupation_category="SALARIED", geography="DOMESTIC_METRO")
    assert case["risk"] == {"band": "LOW", "score": 25, "rule_version": "RISK-v1"}
    assert case["state"] == "CLASSIFIED"


@pytest.mark.ac("AC-06")
def test_ac06_2_score_55_medium_goes_to_review(api):
    case = risk_of(api, date_of_birth="2004-01-15", income_band="BELOW_3L",
                   occupation_category="SELF_EMPLOYED", geography="DOMESTIC_NON_METRO")
    assert (case["risk"]["score"], case["risk"]["band"]) == (55, "MEDIUM")
    assert case["state"] == "MANUAL_REVIEW"
    assert case["decision"]["reason_codes"] == ["RISK_BAND_MEDIUM"]


@pytest.mark.ac("AC-06")
def test_ac06_3_score_70_high(api):
    case = risk_of(api, date_of_birth="1986-01-15", income_band="ABOVE_25L",
                   occupation_category="CASH_INTENSIVE_BUSINESS", geography="DOMESTIC_HIGH_RISK")
    assert (case["risk"]["score"], case["risk"]["band"]) == (70, "HIGH")
    assert case["decision"]["reason_codes"] == ["RISK_BAND_HIGH"]


def publish_v2(api, client, income_points: int) -> str:
    admin = api.staff("admin")
    draft = client.post("/api/admin/rule-versions", json={"name": "income tweak"}, headers=admin)
    assert draft.status_code == 201, draft.text
    body = draft.json()
    points = body["points"]
    points["income_band"]["3L_TO_10L"] = income_points
    resp = client.put(f"/api/admin/rule-versions/{body['version_id']}",
                      json={"low_max": body["low_max"], "medium_max": body["medium_max"], "points": points},
                      headers=admin)
    assert resp.status_code == 200, resp.text
    assert client.post(f"/api/admin/rule-versions/{body['version_id']}/publish", headers=admin).status_code == 200
    return body["version_id"]


@pytest.mark.ac("AC-06")
def test_ac06_4_score_30_is_low_and_31_is_medium(api, client):
    # Age 30 (5) + 3L_TO_10L (10) + STUDENT (10) + DOMESTIC_METRO (5) = 30 under RISK-v1.
    at_30 = risk_of(api, occupation_category="STUDENT")
    assert (at_30["risk"]["score"], at_30["risk"]["band"]) == (30, "LOW")
    publish_v2(api, client, income_points=11)
    at_31 = risk_of(api, occupation_category="STUDENT")
    assert (at_31["risk"]["score"], at_31["risk"]["band"], at_31["risk"]["rule_version"]) == (31, "MEDIUM", "RISK-v2")


@pytest.mark.ac("AC-06")
def test_ac06_5_published_version_edit_is_409_and_unchanged(api, client):
    admin = api.staff("admin")
    before = client.get("/api/admin/rule-versions", headers=admin).json()
    resp = client.put("/api/admin/rule-versions/RISK-v1",
                      json={"low_max": 1, "medium_max": 2, "points": before[0]["points"]}, headers=admin)
    assert resp.status_code == 409
    assert resp.json()["error"] == "RULE_VERSION_IMMUTABLE"
    assert client.get("/api/admin/rule-versions", headers=admin).json() == before
    again = client.post("/api/admin/rule-versions/RISK-v1/publish", headers=admin)
    assert again.status_code == 409


@pytest.mark.ac("AC-06")
def test_ac06_6_new_version_applies_to_later_cases_only(api, client):
    earlier = api.submitted()
    publish_v2(api, client, income_points=20)
    later = api.submitted()
    assert later["case"]["risk"]["rule_version"] == "RISK-v2"
    assert later["case"]["risk"]["score"] == 35
    assert api.case(earlier)["risk"] == {"band": "LOW", "score": 25, "rule_version": "RISK-v1"}


@pytest.mark.ac("AC-06")
def test_ac06_rule_edit_rejects_float_values(api, client):
    admin = api.staff("admin")
    draft = client.post("/api/admin/rule-versions", json={"name": "floaty"}, headers=admin).json()
    resp = client.put(f"/api/admin/rule-versions/{draft['version_id']}",
                      json={"low_max": 30.5, "medium_max": 55, "points": draft["points"]}, headers=admin)
    assert resp.status_code == 422
    assert resp.json()["error"] == "VALIDATION_ERROR"
