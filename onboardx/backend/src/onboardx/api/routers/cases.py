"""Case endpoints for the prospect (own case) and staff."""

from typing import Any

from fastapi import APIRouter, Depends, File, Form, UploadFile

from onboardx.api.deps import case_owner, case_reader, get_services
from onboardx.domain.actor import Actor
from onboardx.services import Services

router = APIRouter(prefix="/api/cases")


@router.get("/{case_id}")
def get_case(case_id: str, _: Actor = Depends(case_reader), services: Services = Depends(get_services)) -> dict:
    return services.cases.get(case_id)


@router.post("/{case_id}/documents", status_code=201)
async def upload_document(
    case_id: str,
    checklist_item: str = Form(...),
    file: UploadFile = File(...),
    actor: Actor = Depends(case_owner),
    services: Services = Depends(get_services),
) -> dict[str, Any]:
    content = await file.read()
    return services.documents.upload(actor, case_id, checklist_item, file.filename or "", content)


@router.post("/{case_id}/submit")
def submit(case_id: str, actor: Actor = Depends(case_owner), services: Services = Depends(get_services)) -> dict:
    return services.submission.submit(actor, case_id)


@router.get("/{case_id}/notifications")
def notifications(
    case_id: str, _: Actor = Depends(case_reader), services: Services = Depends(get_services)
) -> list[dict[str, Any]]:
    return services.cases.notifications(case_id)
