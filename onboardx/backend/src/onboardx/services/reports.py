"""Reports summary: loads timeline facts and delegates aggregation to the domain."""

from typing import Any

from onboardx.domain.reports import CaseFact, DecisionFact, TransitionFact, summarise
from onboardx.services.context import ServiceContext, to_epoch


class ReportService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def summary(self) -> dict[str, Any]:
        repos = self.ctx.repos
        cases = [CaseFact(c["case_id"], c["product"], c["state"], to_epoch(c["created_at"]))
                 for c in repos.cases.list_all()]
        transitions = [TransitionFact(t["case_id"], t["from_state"], t["to_state"], to_epoch(t["at"]))
                       for t in repos.timeline.list_transitions()]
        decisions = [DecisionFact(d["case_id"], d["outcome"], tuple(d["reason_codes"]))
                     for d in repos.decisions.list_all()]
        now = int(self.ctx.now().timestamp())
        return summarise(cases, transitions, decisions, repos.reviews.rejection_reasons(), now)
