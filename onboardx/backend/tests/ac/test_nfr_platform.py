"""Platform NFRs through the API: health, correlation IDs, auth, error envelope, PII-free logs."""

import json
import time

from fastapi.testclient import TestClient

from onboardx.infra.settings import Settings
from onboardx.main import create_app


def test_nfr07_health_is_ok_within_one_second_of_startup(tmp_path):
    started = time.monotonic()
    app = create_app(Settings(db_path=tmp_path / "h.db", frontend_dist=tmp_path / "none"))
    with TestClient(app) as client:
        resp = client.get("/api/health")
    elapsed = time.monotonic() - started
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}
    assert elapsed < 1.0


def test_nfr06_correlation_id_is_set_and_echoed(client):
    generated = client.get("/api/health").headers["X-Correlation-ID"]
    assert len(generated) >= 8
    echoed = client.get("/api/health", headers={"X-Correlation-ID": "abc-123"})
    assert echoed.headers["X-Correlation-ID"] == "abc-123"
    error = client.get("/api/cases/OBX-000001")
    assert error.headers["X-Correlation-ID"]


def test_login_success_and_failure(client):
    ok = client.post("/api/auth/login", json={"username": "admin", "password": "admin123"})
    assert ok.status_code == 200
    assert ok.json()["role"] == "ADMIN" and ok.json()["username"] == "admin" and ok.json()["token"]
    bad = client.post("/api/auth/login", json={"username": "admin", "password": "nope"})
    assert bad.status_code == 401 and bad.json()["error"] == "UNAUTHENTICATED"
    nobody = client.post("/api/auth/login", json={"username": "ghost", "password": "nope"})
    assert nobody.status_code == 401


def test_unknown_api_route_uses_error_envelope(client):
    resp = client.get("/api/does-not-exist")
    assert resp.status_code == 404
    assert resp.json()["error"] == "NOT_FOUND"
    assert set(resp.json()) == {"error", "message", "details"}


def test_nfr04_prospect_token_cannot_reach_staff_endpoints(api, client):
    lead = api.lead()
    headers = api.bearer(lead["prospect_token"])
    for path in ("/api/analyst/cases", "/api/compliance/queue", "/api/admin/users"):
        assert client.get(path, headers=headers).status_code == 403


def test_nfr03_nfr06_logs_are_json_and_free_of_pii(api, capfd):
    lead = api.submitted(full_name="Viktor Andrel Kasimov", email="viktor.k@example.test", phone="+919811111111")
    api.override(lead["case_id"])
    err = capfd.readouterr().err
    lines = [json.loads(line) for line in err.splitlines() if line.startswith("{")]
    assert lines, "expected JSON log lines"
    assert any(line.get("case_id") == lead["case_id"] for line in lines)
    assert all("correlation_id" in line for line in lines)
    for secret in ("Viktor", "Kasimov", "viktor.k@example.test", "9811111111", "SALARIED", "3L_TO_10L"):
        assert secret not in err


def test_frontend_dist_is_served_with_spa_fallback(tmp_path):
    dist = tmp_path / "dist"
    (dist / "assets").mkdir(parents=True)
    (dist / "index.html").write_text("<html>OnboardX</html>")
    (dist / "assets" / "app.js").write_text("console.log(1)")
    app = create_app(Settings(db_path=tmp_path / "s.db", frontend_dist=dist))
    with TestClient(app) as client:
        assert "OnboardX" in client.get("/").text
        assert "OnboardX" in client.get("/analyst/cases").text
        assert client.get("/assets/app.js").text == "console.log(1)"
        assert client.get("/api/health").json() == {"status": "ok"}
        assert client.get("/api/missing").status_code == 404
