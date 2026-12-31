"""Admin console endpoints (reports_spec.md) and admin-only boundaries."""

import pytest

ADMIN_GETS = ["/api/admin/checklists", "/api/admin/rule-versions", "/api/admin/watchlist", "/api/admin/users"]


@pytest.mark.parametrize("path", ADMIN_GETS)
def test_admin_endpoints_refuse_other_roles(api, client, path):
    assert client.get(path, headers=api.staff("analyst")).status_code == 403
    assert client.get(path, headers=api.staff("compliance")).status_code == 403
    assert client.get(path).status_code == 401
    assert client.get(path, headers=api.staff("admin")).status_code == 200


def test_checklist_versions_are_inserted_not_changed(api, client):
    admin = api.staff("admin")
    assert len(client.get("/api/admin/checklists", headers=admin).json()) == 3
    resp = client.post("/api/admin/checklists", json={"product": "SAVINGS", "items": ["ID_PROOF", "PHOTOGRAPH"]},
                       headers=admin)
    assert resp.status_code == 201
    assert resp.json()["version"] == 2
    lead = api.lead()
    assert [c["item"] for c in lead["checklist"]] == ["ID_PROOF", "PHOTOGRAPH"]
    bad = client.post("/api/admin/checklists", json={"product": "SAVINGS", "items": ["SELFIE"]}, headers=admin)
    assert bad.status_code == 422
    assert len(client.get("/api/admin/checklists", headers=admin).json()) == 4


def test_case_keeps_checklist_version_from_registration(api, client):
    lead = api.lead()
    client.post("/api/admin/checklists", json={"product": "SAVINGS", "items": ["ID_PROOF"]},
                headers=api.staff("admin"))
    assert [c["item"] for c in api.case(lead)["checklist"]] == ["ID_PROOF", "ADDRESS_PROOF", "PHOTOGRAPH"]


def test_rule_version_listing_shape(api, client):
    rows = client.get("/api/admin/rule-versions", headers=api.staff("admin")).json()
    assert rows[0]["version_id"] == "RISK-v1"
    assert set(rows[0]) >= {"version_id", "name", "status", "low_max", "medium_max", "points", "published_at"}
    assert rows[0]["points"]["geography"]["FATF_BLACK_LIST"] == 60


def test_unknown_rule_version_is_404(api, client):
    resp = client.post("/api/admin/rule-versions/RISK-v9/publish", headers=api.staff("admin"))
    assert resp.status_code == 404


def test_watchlist_entry_is_used_by_later_screening(api, client):
    admin = api.staff("admin")
    resp = client.post("/api/admin/watchlist",
                       json={"full_name": "Quentin Faux Example", "list_type": "SANCTIONS", "source": "SYNTHETIC"},
                       headers=admin)
    assert resp.status_code == 201
    assert resp.json()["entry_id"] == "WL-0006"
    assert len(client.get("/api/admin/watchlist", headers=admin).json()) == 6
    case = api.submitted(full_name="Quentin Faux Example")["case"]
    assert case["screening"]["hits"][0]["entry_id"] == "WL-0006"
    bad = client.post("/api/admin/watchlist", json={"full_name": "X Y", "list_type": "OTHER", "source": "S"},
                      headers=admin)
    assert bad.status_code == 422


def test_users_can_be_created_and_log_in(api, client):
    admin = api.staff("admin")
    resp = client.post("/api/admin/users", json={"username": "analyst2", "password": "secret123", "role": "KYC_ANALYST"},
                       headers=admin)
    assert resp.status_code == 201
    assert resp.json() == {"username": "analyst2", "role": "KYC_ANALYST", "created_at": "2026-06-01T09:00:00Z"}
    users = client.get("/api/admin/users", headers=admin).json()
    assert all("password_hash" not in u for u in users)
    login = client.post("/api/auth/login", json={"username": "analyst2", "password": "secret123"})
    assert login.status_code == 200 and login.json()["role"] == "KYC_ANALYST"
    dup = client.post("/api/admin/users", json={"username": "analyst2", "password": "secret123", "role": "ADMIN"},
                      headers=admin)
    assert dup.status_code == 422
    prospect_role = client.post("/api/admin/users",
                                json={"username": "p1", "password": "secret123", "role": "PROSPECT"}, headers=admin)
    assert prospect_role.status_code == 422
