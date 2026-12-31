"""KYC analyst workbench: list cases, review documents, raise queries."""

import logging
from typing import Any

from onboardx.domain.actor import Actor
from onboardx.domain.decision import validate_document_review, validate_query
from onboardx.domain.errors import (
    CaseImmutableError,
    InvalidOnboardingStateException,
    NotFoundError,
    ValidationError,
)
from onboardx.domain.lifecycle import State, is_terminal
from onboardx.services.context import ServiceContext
from onboardx.services.views import case_view

log = logging.getLogger("onboardx.services.analyst")

WORKBENCH_STATES = (State.DOCS_SUBMITTED, State.SCREENED, State.CLASSIFIED, State.MANUAL_REVIEW)


class AnalystService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def list_cases(self, state: str | None = None) -> list[dict[str, Any]]:
        if state is not None and state not in WORKBENCH_STATES:
            raise ValidationError.for_fields({"state": "must be one of " + ", ".join(WORKBENCH_STATES)})
        states = [state] if state else list(WORKBENCH_STATES)
        rows = []
        for case in self.ctx.repos.cases.list_in_states(states):
            full = self.ctx.require_case(case["case_id"])
            latest = self.ctx.latest_documents(case["case_id"])
            pending = sum(1 for i in self.ctx.checklist_items(full) if latest.get(i, {}).get("status") == "UPLOADED")
            if pending:
                rows.append({**case, "pending_documents": pending})
        return [
            {k: r[k] for k in ("case_id", "product", "state", "pending_documents", "created_at")} for r in rows
        ]

    def review_document(self, actor: Actor, document_id: int, decision: str, reason_code: str | None) -> dict:
        ctx, repos = self.ctx, self.ctx.repos
        with repos.transaction():
            doc = repos.documents.get(document_id)
            if doc is None:
                raise NotFoundError(f"Document {document_id} not found")
            case = ctx.require_case(doc["case_id"])
            if is_terminal(case["state"]):
                raise CaseImmutableError(f"Case {case['case_id']} is {case['state']} and cannot be modified")
            if case["state"] == State.INITIATED:
                raise InvalidOnboardingStateException("Documents are reviewed after submission")
            latest = ctx.latest_documents(case["case_id"]).get(doc["checklist_item"])
            if latest is None or latest["document_id"] != document_id or doc["status"] != "UPLOADED":
                raise InvalidOnboardingStateException(
                    "Only the latest, not yet reviewed document of an item can be reviewed",
                    {"document_id": document_id, "status": doc["status"]},
                )
            reason = validate_document_review(decision, reason_code)
            repos.reviews.insert(document_id, decision, reason, actor.username, ctx.now_iso())
            ctx.event(case["case_id"], "DOCUMENT_REVIEWED", actor.username,
                      detail=f"{doc['checklist_item']}:{decision}" + (f":{reason}" if reason else ""))
            if decision == "REJECTED":
                ctx.notify(case["case_id"], "DOCUMENT_REJECTED", case["state"])
            ctx.run_decision(case["case_id"])
        log.info("document reviewed", extra={"case_id": case["case_id"], "decision": decision})
        return case_view(ctx, case["case_id"])

    def raise_query(self, actor: Actor, case_id: str, message: str | None) -> dict[str, int]:
        ctx = self.ctx
        with ctx.repos.transaction():
            case = ctx.require_case(case_id)
            if is_terminal(case["state"]):
                raise CaseImmutableError(f"Case {case_id} is {case['state']} and cannot be modified")
            text = validate_query(message)
            query_id = ctx.repos.queries.insert(case_id, actor.username, text, ctx.now_iso())
            ctx.event(case_id, "QUERY_RAISED", actor.username, detail=text)
            ctx.notify(case_id, "QUERY_RAISED", case["state"])
        log.info("query raised", extra={"case_id": case_id})
        return {"query_id": query_id}
