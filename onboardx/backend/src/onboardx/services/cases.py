"""Case reads and the prospect's notification list."""

from typing import Any

from onboardx.services.context import ServiceContext
from onboardx.services.views import case_view


class CaseService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def get(self, case_id: str) -> dict[str, Any]:
        return case_view(self.ctx, case_id)

    def notifications(self, case_id: str) -> list[dict[str, Any]]:
        self.ctx.require_case(case_id)
        return self.ctx.repos.notifications.list_for_case(case_id)
