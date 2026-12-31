# OnboardX HTTP API contract

Shared contract for the backend and frontend. JSON unless stated. Base path `/api`. Errors use `{"error": "<CODE>", "message": "<text>", "details": {...}}`.

Status codes: 401 missing or invalid token (`UNAUTHENTICATED`); 403 wrong role or other case (`FORBIDDEN`); 404 unknown resource (`NOT_FOUND`); 409 state or immutability conflict (`INVALID_ONBOARDING_STATE`, `RULE_VERSION_IMMUTABLE`, `CASE_IMMUTABLE`); 422 validation (`VALIDATION_ERROR`, `CHECKLIST_INCOMPLETE`).

Authentication: `Authorization: Bearer <token>`. Every response carries `X-Correlation-ID` (echoed if the request sent one).

## Public

| Method and path | Body | Response |
| :-- | :-- | :-- |
| GET /api/health | none | 200 `{"status":"ok"}` |
| GET /api/products | none | `[{"product":"SAVINGS","checklist_version":1,"items":[{"item":"ID_PROOF","accepted_types":["PAN_CARD","AADHAAR","PASSPORT"]}]}]` |
| POST /api/auth/login | `{"username","password"}` | `{"token","role","username"}`; 401 on bad credentials |
| POST /api/leads | `{"full_name","email","phone","date_of_birth","product","income_band","occupation_category","geography"}` | 201 `{"case_id","prospect_token","state":"INITIATED","checklist":[...]}` |

Seeded demo staff users (synthetic): `analyst` / `analyst123` (KYC_ANALYST), `compliance` / `compliance123` (COMPLIANCE_OFFICER), `admin` / `admin123` (ADMIN).

## Case (prospect token for own case, or any staff role)

`GET /api/cases/{case_id}` returns:

```json
{
  "case_id": "OBX-000001",
  "product": "SAVINGS",
  "state": "CLASSIFIED",
  "created_at": "2026-01-01T10:00:00Z",
  "checklist": [{"item": "ID_PROOF", "satisfied": true, "latest_document_id": 3}],
  "documents": [{"document_id": 3, "checklist_item": "ID_PROOF", "filename": "pan_card.pdf", "size_bytes": 120,
                 "document_type": "PAN_CARD", "recognised": true, "confidence_bp": 9800, "flags": [],
                 "status": "VERIFIED", "rejection_reason": null, "uploaded_at": "..."}],
  "screening": {"hits": [{"entry_id": "WL-0001", "list_type": "SANCTIONS", "rule": "SCR-EXACT-v1"}], "screened_at": "..."},
  "risk": {"band": "LOW", "score": 25, "rule_version": "RISK-v1"},
  "decision": {"outcome": "APPROVED", "reason_codes": [], "actor": "system", "decided_at": "..."},
  "account": {"account_number": "OBXA0000000001"},
  "timeline": [{"at": "...", "event": "STATE_CHANGED", "from": "INITIATED", "to": "DOCS_SUBMITTED", "actor": "prospect", "detail": null}]
}
```

Staff see the prospect's name and contact under `"prospect"`; the prospect sees their own details too. Fields not yet produced are `null`.

| Method and path | Role | Body | Response |
| :-- | :-- | :-- | :-- |
| POST /api/cases/{case_id}/documents | PROSPECT (own) | multipart: `checklist_item`, `file` | 201 document object |
| POST /api/cases/{case_id}/submit | PROSPECT (own) | none | 200 case object; 422 CHECKLIST_INCOMPLETE with `details.missing_items` |
| GET /api/cases/{case_id}/notifications | PROSPECT (own) or staff | none | `[{"channel","template","state","created_at"}]` |

## KYC analyst

| Method and path | Body | Response |
| :-- | :-- | :-- |
| GET /api/analyst/cases | query `state` optional | `[{"case_id","product","state","pending_documents","created_at"}]` |
| POST /api/analyst/documents/{document_id}/review | `{"decision":"VERIFIED"|"REJECTED","reason_code"}` | 200 case object |
| POST /api/analyst/cases/{case_id}/queries | `{"message"}` | 201 `{"query_id"}` |

## Compliance officer

| Method and path | Body | Response |
| :-- | :-- | :-- |
| GET /api/compliance/queue | none | `[{"case_id","product","risk_band","reason_codes","entered_review_at"}]` oldest first |
| POST /api/compliance/cases/{case_id}/override | `{"decision":"APPROVE"|"REJECT","reason_code","comment"}` | 200 case object |
| POST /api/compliance/cases/{case_id}/risk-band-override | `{"risk_band","reason_code","comment"}` | 200 case object |

## Admin

| Method and path | Body | Response |
| :-- | :-- | :-- |
| GET /api/admin/checklists | none | list of versions |
| POST /api/admin/checklists | `{"product","items":[...]}` | 201 new version |
| GET /api/admin/rule-versions | none | `[{"version_id","name","status","low_max","medium_max","points":{...},"published_at"}]` |
| POST /api/admin/rule-versions | `{"name"}` | 201 draft copied from active |
| PUT /api/admin/rule-versions/{version_id} | `{"low_max","medium_max","points"}` | 200; 409 RULE_VERSION_IMMUTABLE if published |
| POST /api/admin/rule-versions/{version_id}/publish | none | 200 published |
| GET /api/admin/watchlist | none | list |
| POST /api/admin/watchlist | `{"full_name","list_type","source"}` | 201 entry |
| GET /api/admin/users | none | list |
| POST /api/admin/users | `{"username","password","role"}` | 201 user |
| GET /api/reports/summary | none | see `reports_spec.md` |
