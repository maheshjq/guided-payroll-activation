"""KYC analyst and compliance officer endpoints."""

from typing import Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from onboardx.api.deps import get_services, require_role
from onboardx.domain.actor import Actor, Role
from onboardx.infra.logging_setup import case_id_var
from onboardx.services import Services

router = APIRouter(prefix="/api")
analyst_only = require_role(Role.KYC_ANALYST)
compliance_only = require_role(Role.COMPLIANCE_OFFICER)


class ReviewBody(BaseModel):
    decision: Any = None
    reason_code: Any = None


class QueryBody(BaseModel):
    message: Any = None


class OverrideBody(BaseModel):
    decision: Any = None
    reason_code: Any = None
    comment: Any = None


class BandOverrideBody(BaseModel):
    risk_band: Any = None
    reason_code: Any = None
    comment: Any = None


@router.get("/analyst/cases")
def analyst_cases(
    state: str | None = None, _: Actor = Depends(analyst_only), services: Services = Depends(get_services)
) -> list[dict[str, Any]]:
    return services.analyst.list_cases(state)


@router.post("/analyst/documents/{document_id}/review")
def review_document(
    document_id: int, body: ReviewBody, actor: Actor = Depends(analyst_only),
    services: Services = Depends(get_services),
) -> dict:
    return services.analyst.review_document(actor, document_id, body.decision, body.reason_code)


@router.post("/analyst/cases/{case_id}/queries", status_code=201)
def raise_query(
    case_id: str, body: QueryBody, actor: Actor = Depends(analyst_only), services: Services = Depends(get_services)
) -> dict[str, int]:
    case_id_var.set(case_id)
    return services.analyst.raise_query(actor, case_id, body.message)


@router.get("/compliance/queue")
def compliance_queue(
    _: Actor = Depends(compliance_only), services: Services = Depends(get_services)
) -> list[dict[str, Any]]:
    return services.compliance.queue()


@router.post("/compliance/cases/{case_id}/override")
def override(
    case_id: str, body: OverrideBody, actor: Actor = Depends(compliance_only),
    services: Services = Depends(get_services),
) -> dict:
    case_id_var.set(case_id)
    return services.compliance.override(actor, case_id, body.decision, body.reason_code, body.comment)


@router.post("/compliance/cases/{case_id}/risk-band-override")
def risk_band_override(
    case_id: str, body: BandOverrideBody, actor: Actor = Depends(compliance_only),
    services: Services = Depends(get_services),
) -> dict:
    case_id_var.set(case_id)
    return services.compliance.override_risk_band(actor, case_id, body.risk_band, body.reason_code, body.comment)
