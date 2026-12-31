"""Document upload and re-upload (document-checklist_spec.md). Content is hashed, not stored."""

import hashlib
import logging
from typing import Any

from onboardx.domain.actor import Actor
from onboardx.domain.classifier_stub import classify
from onboardx.domain.errors import CaseImmutableError, InvalidOnboardingStateException, ValidationError
from onboardx.domain.lifecycle import State, is_terminal
from onboardx.services.context import ServiceContext
from onboardx.services.views import document_view

log = logging.getLogger("onboardx.services.documents")


class DocumentService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def upload(self, actor: Actor, case_id: str, checklist_item: str, filename: str, content: bytes) -> dict[str, Any]:
        repos = self.ctx.repos
        with repos.transaction():
            case = self.ctx.require_case(case_id)
            if is_terminal(case["state"]):
                raise CaseImmutableError(f"Case {case_id} is {case['state']} and cannot be modified")
            if checklist_item not in self.ctx.checklist_items(case):
                raise ValidationError.for_fields({"checklist_item": "is not on this case's checklist"})
            if not filename.strip():
                raise ValidationError.for_fields({"file": "must have a filename"})
            if case["state"] != State.INITIATED:
                current = self.ctx.latest_documents(case_id).get(checklist_item)
                if current is not None and current["status"] != "REJECTED" and not current["flags"]:
                    raise InvalidOnboardingStateException(
                        "After submission only a rejected or flagged document can be replaced",
                        {"checklist_item": checklist_item, "state": case["state"]},
                    )
            result = classify(filename, checklist_item)
            document_id = repos.documents.insert(
                case_id, checklist_item, filename, len(content), hashlib.sha256(content).hexdigest(),
                result.document_type, result.recognised, result.confidence_bp, list(result.flags), self.ctx.now_iso(),
            )
            self.ctx.event(case_id, "DOCUMENT_UPLOADED", actor.username, detail=checklist_item)
            doc = repos.documents.get(document_id)
        assert doc is not None
        log.info("document uploaded", extra={"case_id": case_id, "flags": len(result.flags)})
        return document_view(doc)
