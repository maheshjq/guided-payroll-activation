"""Shared service context and the case operations every use case relies on."""

import logging
from dataclasses import dataclass
from datetime import UTC, datetime

from onboardx.domain import screening
from onboardx.domain.checklist import DocumentSnapshot, DocumentStatus
from onboardx.domain.classifier_stub import FLAG_AMBIGUOUS
from onboardx.domain.decision import DecisionInputs, decide
from onboardx.domain.errors import NotFoundError
from onboardx.domain.lifecycle import State, assert_transition
from onboardx.domain.risk_rules import MIN_AGE
from onboardx.repositories import Repositories
from onboardx.services.ports import Clock, Security

log = logging.getLogger("onboardx.services")

CHANNELS = ("EMAIL", "SMS")
SYSTEM = "system"
ISO = "%Y-%m-%dT%H:%M:%SZ"


def to_epoch(iso: str) -> int:
    return int(datetime.strptime(iso, ISO).replace(tzinfo=UTC).timestamp())


@dataclass
class ServiceContext:
    repos: Repositories
    clock: Clock
    security: Security

    def now(self) -> datetime:
        return self.clock()

    def now_iso(self) -> str:
        return self.clock().astimezone(UTC).strftime(ISO)

    # Case helpers ---------------------------------------------------------------------------
    def require_case(self, case_id: str) -> dict:
        case = self.repos.cases.get(case_id)
        if case is None:
            raise NotFoundError(f"Case {case_id} not found", {"case_id": case_id})
        return case

    def checklist_items(self, case: dict) -> list[str]:
        version = self.repos.checklists.get_version(case["checklist_version_id"])
        return list(version["items"]) if version else []

    def latest_documents(self, case_id: str) -> dict[str, dict]:
        latest: dict[str, dict] = {}
        for doc in self.repos.documents.list_for_case(case_id):
            latest[doc["checklist_item"]] = doc  # ordered by id, so the last one wins
        return latest

    @staticmethod
    def snapshot(doc: dict) -> DocumentSnapshot:
        return DocumentSnapshot(
            doc["checklist_item"], doc["document_type"], doc["recognised"], doc["status"], tuple(doc["flags"])
        )

    def notify(self, case_id: str, template: str, state: str) -> None:
        at = self.now_iso()
        for channel in CHANNELS:
            self.repos.notifications.insert(case_id, channel, template, state, at)

    def event(self, case_id: str, event: str, actor: str, detail: str | None = None,
              from_state: str | None = None, to_state: str | None = None) -> None:
        self.repos.timeline.insert(case_id, event, from_state, to_state, actor, detail, self.now_iso())

    def transition(self, case_id: str, source: str, target: str, actor: str) -> None:
        """Move a case along one lifecycle edge, with timeline event and notifications."""
        assert_transition(source, target)
        self.repos.cases.update_state(case_id, target, self.now_iso())
        self.event(case_id, "STATE_CHANGED", actor, from_state=source, to_state=target)
        self.notify(case_id, "CASE_STATE_CHANGED", target)
        log.info("case state changed", extra={"case_id": case_id, "from_state": source, "to_state": target})

    def create_account(self, case_id: str, product: str) -> str:
        number = self.repos.accounts.create(case_id, product, self.now_iso())
        self.event(case_id, "ACCOUNT_CREATED", SYSTEM, detail=number)
        log.info("account created", extra={"case_id": case_id})
        return number

    def run_decision(self, case_id: str) -> str | None:
        """The decision step (manual-review_spec.md). Acts only on a CLASSIFIED case."""
        case = self.require_case(case_id)
        if case["state"] != State.CLASSIFIED:
            return None
        classification = self.repos.risk.get(case_id)
        latest_screen = self.repos.screenings.latest(case_id)
        hits = [screening.Hit(h["entry_id"], h["list_type"], h["rule"]) for h in (latest_screen or {}).get("hits", [])]
        latest = self.latest_documents(case_id)
        items = self.checklist_items(case)
        current = [latest[i] for i in items if i in latest]
        outcome = decide(
            DecisionInputs(
                eligible=classification is not None and classification["age_years"] >= MIN_AGE,
                hit_reason_codes=tuple(screening.reason_codes(hits)),
                any_ambiguous=any(FLAG_AMBIGUOUS in d["flags"] for d in current),
                band=case["risk_band"] or "",
                all_verified=len(current) == len(items)
                and all(d["status"] == DocumentStatus.VERIFIED for d in current),
            )
        )
        if outcome.outcome is None:
            return None
        rule_version = classification["rule_version"] if classification else None
        self.repos.decisions.insert(
            case_id, outcome.outcome, list(outcome.reason_codes), rule_version, SYSTEM, self.now_iso()
        )
        self.transition(case_id, State.CLASSIFIED, outcome.outcome, SYSTEM)
        if outcome.outcome == State.APPROVED:
            self.create_account(case_id, case["product"])
        log.info("decision recorded", extra={"case_id": case_id, "outcome": outcome.outcome})
        return outcome.outcome
