"""Submission pipeline: checklist check, screening, classification and decision in one call."""

import logging
from datetime import date
from typing import Any

from onboardx.domain import screening
from onboardx.domain.actor import Actor
from onboardx.domain.checklist import assert_complete
from onboardx.domain.lifecycle import State, assert_transition
from onboardx.domain.risk_rules import assess
from onboardx.repositories.rules import to_rule
from onboardx.services.context import SYSTEM, ServiceContext
from onboardx.services.views import case_view

log = logging.getLogger("onboardx.services.submission")


class SubmissionService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def submit(self, actor: Actor, case_id: str) -> dict[str, Any]:
        ctx, repos = self.ctx, self.ctx.repos
        with repos.transaction():
            case = ctx.require_case(case_id)
            assert_transition(case["state"], State.DOCS_SUBMITTED)
            latest = {item: ctx.snapshot(doc) for item, doc in ctx.latest_documents(case_id).items()}
            assert_complete(ctx.checklist_items(case), latest)
            ctx.transition(case_id, State.INITIATED, State.DOCS_SUBMITTED, actor.username)
            self._screen(case)
            self._classify(case)
            ctx.run_decision(case_id)
        return case_view(ctx, case_id)

    def _screen(self, case: dict) -> None:
        entries = [
            screening.WatchlistEntry(e["entry_id"], e["full_name"], e["list_type"])
            for e in self.ctx.repos.watchlist.list()
        ]
        hits = screening.screen(case["full_name"], entries)
        self.ctx.repos.screenings.insert(
            case["case_id"], len(entries),
            [{"entry_id": h.entry_id, "list_type": h.list_type, "rule": h.rule} for h in hits],
            self.ctx.now_iso(),
        )
        self.ctx.transition(case["case_id"], State.DOCS_SUBMITTED, State.SCREENED, SYSTEM)
        log.info("screening completed", extra={"case_id": case["case_id"], "hits": len(hits)})

    def _classify(self, case: dict) -> None:
        rule = to_rule(self.ctx.repos.rules.active())
        result = assess(
            rule, date.fromisoformat(case["date_of_birth"]), case["income_band"], case["occupation_category"],
            case["geography"], self.ctx.now().date(),
        )
        at = self.ctx.now_iso()
        self.ctx.repos.risk.insert(
            case["case_id"], result.rule_version, result.age_years, result.breakdown, result.score, result.band, at
        )
        self.ctx.repos.cases.set_risk_band(case["case_id"], result.band, at)
        self.ctx.transition(case["case_id"], State.SCREENED, State.CLASSIFIED, SYSTEM)
        log.info("risk classified", extra={"case_id": case["case_id"], "band": result.band})
