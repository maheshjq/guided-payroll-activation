"""Lead capture (lead-capture_spec.md) and the public product catalogue."""

import logging
from typing import Any

from onboardx.domain.checklist import ACCEPTED_TYPES
from onboardx.domain.lifecycle import State
from onboardx.domain.validation import PRODUCTS, validate_lead
from onboardx.services.auth import PROSPECT_ACTOR
from onboardx.services.context import ServiceContext
from onboardx.services.views import checklist_view

log = logging.getLogger("onboardx.services.leads")


class LeadService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def products(self) -> list[dict[str, Any]]:
        out = []
        for product in PRODUCTS:
            version = self.ctx.repos.checklists.current_version(product)
            if version is None:
                continue
            out.append({
                "product": product,
                "checklist_version": version["version"],
                "items": [{"item": i, "accepted_types": list(ACCEPTED_TYPES.get(i, ()))} for i in version["items"]],
            })
        return out

    def register(self, payload: dict[str, Any]) -> dict[str, Any]:
        details = validate_lead(payload, self.ctx.now().date())
        token = self.ctx.security.new_token()
        repos = self.ctx.repos
        with repos.transaction():
            version = repos.checklists.current_version(details.product)
            assert version is not None, "every product has a seeded checklist"
            at = self.ctx.now_iso()
            case_id = repos.cases.create(
                product=details.product,
                checklist_version_id=version["id"],
                full_name=details.full_name,
                email=details.email,
                phone=details.phone,
                date_of_birth=details.date_of_birth.isoformat(),
                income_band=details.income_band,
                occupation_category=details.occupation_category,
                geography=details.geography,
                at=at,
            )
            repos.cases.add_token(self.ctx.security.token_digest(token), case_id, at)
            self.ctx.event(case_id, "CASE_CREATED", PROSPECT_ACTOR, to_state=State.INITIATED)
            case = self.ctx.require_case(case_id)
        log.info("lead registered", extra={"case_id": case_id, "product": details.product})
        return {
            "case_id": case_id,
            "prospect_token": token,
            "state": State.INITIATED.value,
            "checklist": checklist_view(self.ctx, case, {}),
        }
