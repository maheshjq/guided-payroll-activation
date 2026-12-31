"""Create synthetic demo cases through the services: `python -m onboardx.demo_seed`.

All names are fictitious. Skips seeding when the database already holds cases.
"""

from datetime import UTC, datetime
from pathlib import Path

from onboardx.domain.actor import Actor, Role
from onboardx.infra import security
from onboardx.infra.db import connect
from onboardx.infra.migrations import apply_migrations
from onboardx.infra.settings import BACKEND_DIR, load_settings
from onboardx.repositories import Repositories
from onboardx.services import Services

FIXTURES_DIR = BACKEND_DIR / "seed" / "fixtures"
PROSPECT = Actor("prospect", Role.PROSPECT)
ANALYST = Actor("analyst", Role.KYC_ANALYST)
FILES = {"ID_PROOF": "pan_card.pdf", "ADDRESS_PROOF": "utility_bill.pdf", "PHOTOGRAPH": "photograph.jpg"}
BASE = {
    "email": "demo.prospect@example.test",
    "phone": "+919800000000",
    "date_of_birth": "1990-04-12",
    "product": "SAVINGS",
    "income_band": "3L_TO_10L",
    "occupation_category": "SALARIED",
    "geography": "DOMESTIC_METRO",
}
SCENARIOS = {
    "approved": {"full_name": "Demo Lakshmi Approved"},
    "watchlist_review": {"full_name": "Orlo Benedikt Strand"},
    "medium_risk": {"full_name": "Demo Kiran Medium", "date_of_birth": "2004-02-01", "income_band": "BELOW_3L",
                    "occupation_category": "SELF_EMPLOYED", "geography": "DOMESTIC_NON_METRO"},
    "initiated": {"full_name": "Demo Ravi Pending"},
    "rejected": {"full_name": "Demo Young Applicant", "date_of_birth": "2012-07-20"},
}


def _now() -> datetime:
    return datetime.now(UTC)


def _upload_all(services: Services, case_id: str, only: tuple[str, ...] | None = None) -> None:
    for item, name in FILES.items():
        if only is None or item in only:
            services.documents.upload(PROSPECT, case_id, item, name, (FIXTURES_DIR / name).read_bytes())


def seed(db_path: str | Path) -> dict[str, str]:
    conn = connect(db_path)
    try:
        apply_migrations(conn)
        services = Services(Repositories(conn), _now, security)
        if services.ctx.repos.cases.list_all():
            return {}
        created: dict[str, str] = {}
        for key, overrides in SCENARIOS.items():
            case_id = services.leads.register({**BASE, **overrides})["case_id"]
            created[key] = case_id
            if key == "initiated":
                _upload_all(services, case_id, only=("ID_PROOF",))
                continue
            _upload_all(services, case_id)
            case = services.submission.submit(Actor("prospect", Role.PROSPECT, case_id), case_id)
            if key == "approved":
                for doc in case["documents"]:
                    services.analyst.review_document(ANALYST, doc["document_id"], "VERIFIED", None)
        return created
    finally:
        conn.close()


def main() -> None:
    created = seed(load_settings().db_path)
    if not created:
        print("Database already holds cases; demo seed skipped.")
    for scenario, case_id in created.items():
        print(f"{scenario}: {case_id}")


if __name__ == "__main__":
    main()
