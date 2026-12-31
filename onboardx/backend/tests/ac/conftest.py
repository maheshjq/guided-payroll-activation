"""API-level fixtures: a FastAPI TestClient over a fresh temporary database and a controllable clock."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from onboardx.infra.settings import Settings
from onboardx.main import create_app

FIXTURE_FILES = {
    "ID_PROOF": "pan_card.pdf",
    "ADDRESS_PROOF": "utility_bill.pdf",
    "PHOTOGRAPH": "photograph.jpg",
    "BUSINESS_PROOF": "business_registration.pdf",
    "PASSPORT": "passport.pdf",
    "OVERSEAS_ADDRESS_PROOF": "overseas_address_proof.pdf",
}

LOW_RISK_LEAD = {
    "full_name": "Asha Test Kumar",
    "email": "asha.test@example.test",
    "phone": "+919800000001",
    "date_of_birth": "1996-01-15",  # age 30 on the test clock
    "product": "SAVINGS",
    "income_band": "3L_TO_10L",
    "occupation_category": "SALARIED",
    "geography": "DOMESTIC_METRO",
}


class Clock:
    def __init__(self) -> None:
        self.now = datetime(2026, 6, 1, 9, 0, 0, tzinfo=UTC)

    def __call__(self) -> datetime:
        return self.now

    def advance(self, seconds: int) -> None:
        self.now += timedelta(seconds=seconds)


class Api:
    """Small helper over the HTTP contract so tests read like the acceptance criteria."""

    def __init__(self, client: TestClient, clock: Clock, db_path) -> None:
        self.client = client
        self.clock = clock
        self.db_path = db_path
        self._staff: dict[str, dict[str, str]] = {}

    @contextmanager
    def db(self) -> Iterator[sqlite3.Connection]:
        """A raw connection that bypasses the application, closed on exit."""
        conn = sqlite3.connect(self.db_path, isolation_level=None)
        try:
            yield conn
        finally:
            conn.close()

    def count(self, sql: str, *params) -> int:
        with self.db() as conn:
            return conn.execute(sql, params).fetchone()[0]

    @staticmethod
    def bearer(token: str) -> dict[str, str]:
        return {"Authorization": f"Bearer {token}"}

    def staff(self, username: str) -> dict[str, str]:
        if username not in self._staff:
            resp = self.client.post("/api/auth/login", json={"username": username, "password": f"{username}123"})
            assert resp.status_code == 200, resp.text
            self._staff[username] = self.bearer(resp.json()["token"])
        return self._staff[username]

    def lead(self, **overrides) -> dict:
        resp = self.client.post("/api/leads", json={**LOW_RISK_LEAD, **overrides})
        assert resp.status_code == 201, resp.text
        return resp.json()

    def upload(self, lead: dict, item: str, filename: str | None = None, content: bytes = b"synthetic"):
        return self.client.post(
            f"/api/cases/{lead['case_id']}/documents",
            data={"checklist_item": item},
            files={"file": (filename or FIXTURE_FILES[item], content, "application/octet-stream")},
            headers=self.bearer(lead["prospect_token"]),
        )

    def upload_all(self, lead: dict, skip: tuple[str, ...] = ()) -> None:
        for entry in lead["checklist"]:
            if entry["item"] not in skip:
                resp = self.upload(lead, entry["item"])
                assert resp.status_code == 201, resp.text

    def submit(self, lead: dict):
        return self.client.post(f"/api/cases/{lead['case_id']}/submit", headers=self.bearer(lead["prospect_token"]))

    def submitted(self, **overrides) -> dict:
        lead = self.lead(**overrides)
        self.upload_all(lead)
        resp = self.submit(lead)
        assert resp.status_code == 200, resp.text
        lead["case"] = resp.json()
        return lead

    def case(self, lead: dict) -> dict:
        resp = self.client.get(f"/api/cases/{lead['case_id']}", headers=self.bearer(lead["prospect_token"]))
        assert resp.status_code == 200, resp.text
        return resp.json()

    def review(self, document_id: int, decision: str = "VERIFIED", reason_code: str | None = None, who="analyst"):
        return self.client.post(
            f"/api/analyst/documents/{document_id}/review",
            json={"decision": decision, "reason_code": reason_code},
            headers=self.staff(who),
        )

    def verify_all(self, lead: dict) -> dict:
        case = self.case(lead)
        for entry in case["checklist"]:
            resp = self.review(entry["latest_document_id"])
            assert resp.status_code == 200, resp.text
            case = resp.json()
        return case

    def override(self, case_id: str, decision="APPROVE", reason_code="CLEARED_FALSE_POSITIVE",
                 comment="Checked against secondary records", who="compliance"):
        return self.client.post(
            f"/api/compliance/cases/{case_id}/override",
            json={"decision": decision, "reason_code": reason_code, "comment": comment},
            headers=self.staff(who),
        )

    def band_override(self, case_id: str, risk_band: str, who="compliance", reason_code="RISK_ACCEPTED_EDD",
                      comment="Enhanced due diligence completed"):
        return self.client.post(
            f"/api/compliance/cases/{case_id}/risk-band-override",
            json={"risk_band": risk_band, "reason_code": reason_code, "comment": comment},
            headers=self.staff(who),
        )


@pytest.fixture
def clock():
    return Clock()


@pytest.fixture
def db_path(tmp_path):
    return tmp_path / "onboardx-api.db"


@pytest.fixture
def app(tmp_path, db_path, clock):
    return create_app(Settings(db_path=db_path, frontend_dist=tmp_path / "no-dist"), clock=clock)


@pytest.fixture
def client(app):
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def api(client, clock, db_path):
    return Api(client, clock, db_path)
