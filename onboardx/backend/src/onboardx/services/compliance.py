"""Compliance officer queue, decision override and risk-band override, all audited."""

import logging
from typing import Any

from onboardx.domain.actor import Actor
from onboardx.domain.decision import validate_band_override, validate_override
from onboardx.domain.errors import CaseImmutableError, InvalidOnboardingStateException, ValidationError
from onboardx.domain.lifecycle import State, is_terminal
from onboardx.services.context import ServiceContext
from onboardx.services.views import case_view

log = logging.getLogger("onboardx.services.compliance")


class ComplianceService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def queue(self) -> list[dict[str, Any]]:
        repos = self.ctx.repos
        rows = []
        for case in repos.cases.list_in_states([State.MANUAL_REVIEW]):
            entered = [
                e["at"] for e in repos.timeline.list_for_case(case["case_id"])
                if e["event"] == "STATE_CHANGED" and e["to_state"] == State.MANUAL_REVIEW
            ]
            decision = repos.decisions.latest(case["case_id"])
            full = self.ctx.require_case(case["case_id"])
            rows.append({
                "case_id": case["case_id"],
                "product": case["product"],
                "risk_band": full["risk_band"],
                "reason_codes": decision["reason_codes"] if decision else [],
                "entered_review_at": entered[-1] if entered else case["created_at"],
            })
        return sorted(rows, key=lambda r: (r["entered_review_at"], r["case_id"]))

    def override(self, actor: Actor, case_id: str, decision: str, reason_code: str | None,
                 comment: str | None) -> dict[str, Any]:
        ctx, repos = self.ctx, self.ctx.repos
        with repos.transaction():
            case = ctx.require_case(case_id)
            if case["state"] != State.MANUAL_REVIEW:
                raise InvalidOnboardingStateException(
                    f"Only MANUAL_REVIEW cases can be overridden; case is {case['state']}",
                    {"state": case["state"]},
                )
            target = validate_override(decision, reason_code, comment)
            assert reason_code is not None and comment is not None
            at = ctx.now_iso()
            repos.overrides.insert(case_id, actor.username, decision, case["state"], target, reason_code,
                                   comment.strip(), at)
            classification = repos.risk.get(case_id)
            repos.decisions.insert(case_id, target, [reason_code],
                                   classification["rule_version"] if classification else None, actor.username, at)
            ctx.event(case_id, "OVERRIDE", actor.username, detail=reason_code)
            ctx.transition(case_id, State.MANUAL_REVIEW, target, actor.username)
            if target == State.APPROVED:
                ctx.create_account(case_id, case["product"])
        log.info("override recorded", extra={"case_id": case_id, "outcome": target})
        return case_view(ctx, case_id)

    def override_risk_band(self, actor: Actor, case_id: str, risk_band: str, reason_code: str | None,
                           comment: str | None) -> dict[str, Any]:
        ctx, repos = self.ctx, self.ctx.repos
        with repos.transaction():
            case = ctx.require_case(case_id)
            if is_terminal(case["state"]):
                raise CaseImmutableError(f"Case {case_id} is {case['state']} and cannot be modified")
            if case["risk_band"] is None:
                raise InvalidOnboardingStateException("The case has no risk band yet", {"state": case["state"]})
            validate_band_override(risk_band, reason_code, comment)
            if risk_band == case["risk_band"]:
                raise ValidationError.for_fields({"risk_band": "is already the case's band"})
            assert reason_code is not None and comment is not None
            at = ctx.now_iso()
            repos.band_overrides.insert(case_id, actor.username, case["risk_band"], risk_band, reason_code,
                                        comment.strip(), at)
            repos.cases.set_risk_band(case_id, risk_band, at)
            ctx.event(case_id, "RISK_BAND_OVERRIDE", actor.username, detail=f"{case['risk_band']}->{risk_band}")
            ctx.run_decision(case_id)
        log.info("risk band overridden", extra={"case_id": case_id, "band": risk_band})
        return case_view(ctx, case_id)
