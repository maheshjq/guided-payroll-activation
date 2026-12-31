"""NFR-08: an approved case cannot be modified through any use case."""

from datetime import UTC, datetime

import pytest

from onboardx.domain.actor import Actor, Role
from onboardx.domain.errors import CaseImmutableError, InvalidOnboardingStateException
from onboardx.domain.lifecycle import ALLOWED_TRANSITIONS, State
from onboardx.infra import security
from onboardx.services import Services

PROSPECT = Actor("prospect", Role.PROSPECT)
ANALYST = Actor("analyst", Role.KYC_ANALYST)
OFFICER = Actor("compliance", Role.COMPLIANCE_OFFICER)
LEAD = {
    "full_name": "Asha Test Kumar", "email": "asha@example.test", "phone": "9800000001",
    "date_of_birth": "1996-01-15", "product": "SAVINGS", "income_band": "3L_TO_10L",
    "occupation_category": "SALARIED", "geography": "DOMESTIC_METRO",
}
FILES = {"ID_PROOF": "pan_card.pdf", "ADDRESS_PROOF": "utility_bill.pdf", "PHOTOGRAPH": "photograph.jpg"}


@pytest.fixture
def services(repos):
    return Services(repos, lambda: datetime(2026, 6, 1, 9, tzinfo=UTC), security)


@pytest.fixture
def approved(services):
    case_id = services.leads.register(LEAD)["case_id"]
    for item, name in FILES.items():
        services.documents.upload(PROSPECT, case_id, item, name, b"x")
    case = services.submission.submit(PROSPECT, case_id)
    for doc in case["documents"]:
        case = services.analyst.review_document(ANALYST, doc["document_id"], "VERIFIED", None)
    assert case["state"] == "APPROVED"
    return case


def test_arch_no_transition_leaves_approved():
    assert ALLOWED_TRANSITIONS[State.APPROVED] == frozenset()
    assert ALLOWED_TRANSITIONS[State.REJECTED] == frozenset()


@pytest.mark.ac("AC-08")
def test_ac08_3_every_mutating_use_case_refuses_an_approved_case(services, approved):
    case_id = approved["case_id"]
    doc_id = approved["documents"][0]["document_id"]
    attempts = [
        lambda: services.documents.upload(PROSPECT, case_id, "ID_PROOF", "passport.pdf", b"x"),
        lambda: services.submission.submit(PROSPECT, case_id),
        lambda: services.analyst.review_document(ANALYST, doc_id, "REJECTED", "DOC_EXPIRED"),
        lambda: services.analyst.raise_query(ANALYST, case_id, "One more thing"),
        lambda: services.compliance.override(OFFICER, case_id, "REJECT", "POLICY_DECLINE", "Changed my mind now"),
        lambda: services.compliance.override_risk_band(OFFICER, case_id, "HIGH", "RISK_ACCEPTED_EDD", "Adverse news"),
    ]
    for attempt in attempts:
        with pytest.raises((CaseImmutableError, InvalidOnboardingStateException)):
            attempt()
    assert services.cases.get(case_id) == approved
