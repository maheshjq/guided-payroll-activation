"""Admin console and reports (ADMIN only)."""

from typing import Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from onboardx.api.deps import get_services, require_role
from onboardx.domain.actor import Actor, Role
from onboardx.services import Services

admin_only = require_role(Role.ADMIN)
router = APIRouter(prefix="/api", dependencies=[Depends(admin_only)])


class ChecklistBody(BaseModel):
    product: Any = None
    items: Any = None


class RuleDraftBody(BaseModel):
    name: Any = None


class RuleEditBody(BaseModel):
    low_max: Any = None
    medium_max: Any = None
    points: Any = None


class WatchlistBody(BaseModel):
    full_name: Any = None
    list_type: Any = None
    source: Any = None


class UserBody(BaseModel):
    username: Any = None
    password: Any = None
    role: Any = None


@router.get("/admin/checklists")
def list_checklists(services: Services = Depends(get_services)) -> list[dict[str, Any]]:
    return services.admin.list_checklists()


@router.post("/admin/checklists", status_code=201)
def create_checklist(body: ChecklistBody, services: Services = Depends(get_services)) -> dict[str, Any]:
    return services.admin.create_checklist(body.product, body.items)


@router.get("/admin/rule-versions")
def list_rule_versions(services: Services = Depends(get_services)) -> list[dict[str, Any]]:
    return services.admin.list_rule_versions()


@router.post("/admin/rule-versions", status_code=201)
def create_rule_draft(body: RuleDraftBody, services: Services = Depends(get_services)) -> dict[str, Any]:
    return services.admin.create_rule_draft(body.name)


@router.put("/admin/rule-versions/{version_id}")
def update_rule_draft(
    version_id: str, body: RuleEditBody, services: Services = Depends(get_services)
) -> dict[str, Any]:
    return services.admin.update_rule_draft(version_id, body.low_max, body.medium_max, body.points)


@router.post("/admin/rule-versions/{version_id}/publish")
def publish_rule(version_id: str, services: Services = Depends(get_services)) -> dict[str, Any]:
    return services.admin.publish_rule(version_id)


@router.get("/admin/watchlist")
def list_watchlist(services: Services = Depends(get_services)) -> list[dict[str, Any]]:
    return services.admin.list_watchlist()


@router.post("/admin/watchlist", status_code=201)
def add_watchlist_entry(body: WatchlistBody, services: Services = Depends(get_services)) -> dict[str, Any]:
    return services.admin.add_watchlist_entry(body.full_name, body.list_type, body.source)


@router.get("/admin/users")
def list_users(services: Services = Depends(get_services)) -> list[dict[str, Any]]:
    return services.admin.list_users()


@router.post("/admin/users", status_code=201)
def create_user(body: UserBody, services: Services = Depends(get_services)) -> dict[str, Any]:
    return services.admin.create_user(body.username, body.password, body.role)


@router.get("/reports/summary")
def reports_summary(_: Actor = Depends(admin_only), services: Services = Depends(get_services)) -> dict[str, Any]:
    return services.reports.summary()
