"""Read models: the case object and checklist views of api_contract.md."""

from typing import Any

from onboardx.domain.checklist import ACCEPTED_TYPES, item_satisfied
from onboardx.services.context import ServiceContext

PROSPECT_FIELDS = (
    "full_name", "email", "phone", "date_of_birth", "income_band", "occupation_category", "geography",
)
DOCUMENT_FIELDS = (
    "document_id", "checklist_item", "filename", "size_bytes", "document_type", "recognised",
    "confidence_bp", "flags", "status", "rejection_reason", "uploaded_at",
)


def checklist_view(ctx: ServiceContext, case: dict, latest: dict[str, dict] | None = None) -> list[dict[str, Any]]:
    latest = latest if latest is not None else ctx.latest_documents(case["case_id"])
    rows = []
    for item in ctx.checklist_items(case):
        doc = latest.get(item)
        rows.append({
            "item": item,
            "satisfied": item_satisfied(item, ctx.snapshot(doc) if doc else None),
            "latest_document_id": doc["document_id"] if doc else None,
            "accepted_types": list(ACCEPTED_TYPES.get(item, ())),
        })
    return rows


def document_view(doc: dict) -> dict[str, Any]:
    return {key: doc[key] for key in DOCUMENT_FIELDS}


def case_view(ctx: ServiceContext, case_id: str) -> dict[str, Any]:
    repos = ctx.repos
    case = ctx.require_case(case_id)
    docs = repos.documents.list_for_case(case_id)
    latest = {d["checklist_item"]: d for d in docs}
    screen = repos.screenings.latest(case_id)
    classification = repos.risk.get(case_id)
    decision = repos.decisions.latest(case_id)
    account = repos.accounts.get_for_case(case_id)
    overrides = [
        {"type": "DECISION", "actor": o["actor"], "from": o["from_state"], "to": o["to_state"],
         "reason_code": o["reason_code"], "comment": o["comment"], "created_at": o["created_at"]}
        for o in repos.overrides.list_for_case(case_id)
    ] + [
        {"type": "RISK_BAND", "actor": o["actor"], "from": o["previous_band"], "to": o["new_band"],
         "reason_code": o["reason_code"], "comment": o["comment"], "created_at": o["created_at"]}
        for o in repos.band_overrides.list_for_case(case_id)
    ]
    return {
        "case_id": case["case_id"],
        "product": case["product"],
        "state": case["state"],
        "created_at": case["created_at"],
        "prospect": {key: case[key] for key in PROSPECT_FIELDS},
        "checklist": checklist_view(ctx, case, latest),
        "documents": [document_view(d) for d in docs],
        "screening": {"hits": screen["hits"], "screened_at": screen["screened_at"]} if screen else None,
        "risk": (
            {"band": case["risk_band"], "score": classification["score"],
             "rule_version": classification["rule_version"]}
            if classification else None
        ),
        "decision": (
            {"outcome": decision["outcome"], "reason_codes": decision["reason_codes"],
             "actor": decision["actor"], "decided_at": decision["decided_at"]}
            if decision else None
        ),
        "account": {"account_number": account["account_number"]} if account else None,
        "overrides": sorted(overrides, key=lambda o: o["created_at"]),
        "timeline": [
            {"at": e["at"], "event": e["event"], "from": e["from_state"], "to": e["to_state"],
             "actor": e["actor"], "detail": e["detail"]}
            for e in repos.timeline.list_for_case(case_id)
        ],
    }
