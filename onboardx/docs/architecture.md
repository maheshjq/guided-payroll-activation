# OnboardX backend architecture

OnboardX is a layered FastAPI application over SQLite in which every rule lives in a pure domain package and every audit record is protected twice: by insert-only repositories and by SQLite triggers. This document describes the layers, the main flow, the data model and how each non-functional requirement is enforced. The specifications in `specs/` remain the source of truth; this document describes the code that implements them.

## Layers

| Layer | Package | Responsibility | May import |
| :-- | :-- | :-- | :-- |
| Controllers | `onboardx.api` | FastAPI routers, request bodies, the error envelope, the authentication and role boundary (`current_actor`, `require_role`, `case_reader`, `case_owner`) | services, domain, infra |
| Services | `onboardx.services` | Use cases: lead registration, upload, submission pipeline, analyst review, compliance overrides, admin console, reports. Receive an `Actor`, never a token | repositories, domain |
| Repositories | `onboardx.repositories` | SQLite access only. Insert-only classes for audit tables; the rule-version repository refuses to change a published version | domain |
| Domain | `onboardx.domain` | Pure rules: lifecycle, checklist, classifier stub, screening, risk rules, decision procedure, validation, reports, errors, actor | standard library only |
| Infrastructure | `onboardx.infra` | Connection, migration runner, JSON logging and PII masking, correlation-ID middleware, password hashing, settings | standard library, starlette |

Services depend on two ports defined in `services/ports.py`: a `Clock` (a callable returning the current UTC time) and `Security` (password hashing and token digests). `main.py` and `api/deps.py` wire the infra implementations into the services, so services never import infra or FastAPI. Three import-linter contracts in `backend/pyproject.toml` enforce this, and `tests/architecture/` runs them.

```mermaid
flowchart TB
    subgraph api["api (controllers)"]
        routers["routers: public, cases, staff, admin"]
        deps["deps: current_actor, require_role, case_reader, case_owner"]
        errors["errors: envelope and status mapping"]
    end
    subgraph services["services (use cases)"]
        uc["leads, documents, submission, analyst, compliance, admin, reports, auth"]
        ctx["ServiceContext: transition, run_decision, notify, create_account"]
        ports["ports: Clock, Security"]
    end
    subgraph repositories["repositories (SQLite only)"]
        repos["Repositories unit of work and insert-only repositories"]
    end
    subgraph domain["domain (pure)"]
        rules["lifecycle, checklist, classifier_stub, screening, risk_rules, decision, validation, reports, errors, actor"]
    end
    subgraph infra["infra"]
        db["db, migrations, logging_setup, middleware, security, settings"]
    end
    sqlite[("SQLite with triggers")]
    routers --> deps
    routers --> uc
    deps --> uc
    uc --> ctx
    uc --> repos
    ctx --> repos
    uc --> rules
    repos --> rules
    repos --> sqlite
    api --> infra
    infra -. implements .-> ports
    infra --> sqlite
```

## Lead to account flow

Submission runs screening, classification and the decision step inside one transaction. A LOW-risk case with no hit waits in CLASSIFIED; the analyst's last verification triggers the decision step again, which approves the case and creates the stubbed account.

```mermaid
sequenceDiagram
    actor P as Prospect
    actor A as KYC analyst
    participant API as api
    participant S as services
    participant D as domain
    participant DB as SQLite
    P->>API: POST /api/leads
    API->>S: leads.register(payload)
    S->>D: validate_lead
    S->>DB: insert case (INITIATED), token digest, CASE_CREATED event
    API-->>P: 201 case_id, prospect_token, checklist
    loop each checklist item
        P->>API: POST /api/cases/{id}/documents
        API->>S: documents.upload(actor, ...)
        S->>D: classify(filename, item)
        S->>DB: insert document (metadata and SHA-256 only)
        API-->>P: 201 document with type, confidence_bp, flags
    end
    P->>API: POST /api/cases/{id}/submit
    API->>S: submission.submit(actor, id)
    S->>D: assert_transition, assert_complete
    S->>DB: INITIATED to DOCS_SUBMITTED
    S->>D: screen(name, watchlist)
    S->>DB: insert screening result, DOCS_SUBMITTED to SCREENED
    S->>D: assess(active rule version, age, income, occupation, geography)
    S->>DB: insert classification, set band, SCREENED to CLASSIFIED
    S->>D: decide(inputs)
    Note over S,D: LOW, no hit, not yet verified: stay CLASSIFIED
    API-->>P: 200 case object
    loop each latest document
        A->>API: POST /api/analyst/documents/{doc}/review VERIFIED
        API->>S: analyst.review_document(actor, ...)
        S->>DB: insert document review
        S->>D: decide(inputs)
    end
    S->>DB: insert decision APPROVED, CLASSIFIED to APPROVED
    S->>DB: insert account OBXA plus ten digits
    API-->>A: 200 case object with account
```

Every state change also writes a `STATE_CHANGED` timeline event and one notification per channel (EMAIL and SMS) to the outbox.

## Data model

| Table | Holds | Mutability |
| :-- | :-- | :-- |
| `schema_migrations` | Applied migration filename and SHA-256 | Append-only (triggers created by the runner) |
| `users`, `staff_sessions`, `prospect_tokens` | Staff users with PBKDF2 hashes; token digests only | Insert and read; not audit data |
| `checklist_versions`, `checklist_items` | Versioned product checklists | Append-only |
| `rule_versions` | Risk rule versions with integer thresholds and points | DRAFT editable; PUBLISHED immutable (trigger) |
| `watchlist_entries` | Fictitious sanctions and PEP names | Append-only |
| `cases` | Case identity, prospect details, current state and current risk band | Guarded: identity columns immutable, only lifecycle edges, terminal cases frozen, band changes need an override row, never deleted |
| `documents` | Upload metadata, SHA-256, classification result | Append-only |
| `document_reviews` | VERIFIED or REJECTED with reason; the latest gives a document's status | Append-only |
| `screening_results` | Watchlist size and hits per run | Append-only |
| `risk_classifications` | Rule version, age, breakdown, integer score and band; one per case | Append-only, unique per case |
| `decisions` | Outcome, reason codes, rule version, actor | Append-only |
| `overrides` | Compliance decision overrides with actor, states, reason, comment | Append-only |
| `risk_band_overrides` | Band re-assignments with actor, previous and new band, reason, comment | Append-only |
| `accounts` | Stubbed account number per case | Append-only, unique per case |
| `notifications` | Outbox rows (case_id, channel, template, state) | Append-only |
| `queries` | Analyst queries | Append-only |
| `timeline_events` | Every creation, state change, upload, review, query and override | Append-only |

Append-only tables carry two triggers each, `<table>_no_update` and `<table>_no_delete`, that call `RAISE(ABORT, 'APPEND_ONLY: <table>')`. Their repositories expose only insert and read methods, which an architecture test checks. A document's status is not stored on the document; it is derived from its latest review, so reviews never update documents.

The current band lives on `cases.risk_band`. Two triggers guard it: the first value must equal the recorded classification, and any later change must match the most recent `risk_band_overrides` row for the case (previous band equals the old value, new band equals the new value). A band change without an audit row is therefore impossible at the storage layer, not only in the service.

## Response shapes not fixed by the contract

The case object follows `api_contract.md` and adds two read-only fields: `prospect` (also returned to staff) and `overrides`, a list of decision and band overrides with actor, from, to, reason code, comment and time. Checklist entries add `accepted_types`.

`GET /api/reports/summary` returns:

```json
{
  "tat_by_product": {"SAVINGS": {"decided_cases": 1, "avg_seconds": 1800}, "CURRENT": {"decided_cases": 0, "avg_seconds": null}},
  "funnel": {"INITIATED": 2, "DOCS_SUBMITTED": 2, "SCREENED": 2, "CLASSIFIED": 2, "MANUAL_REVIEW": 1, "APPROVED": 1, "REJECTED": 0},
  "manual_review_backlog": {"count": 1, "oldest_age_seconds": 600},
  "avg_time_per_stage": [{"from": "INITIATED", "to": "DOCS_SUBMITTED", "count": 2, "avg_seconds": 450}],
  "top_rejection_reasons": [{"reason_code": "POLICY_DECLINE", "count": 1}],
  "dropped_leads": 0
}
```

The figures are illustrative.

## How each NFR is enforced

| NFR | Enforcement | Evidence |
| :-- | :-- | :-- |
| NFR-01 integers | Points, thresholds, scores and confidence are `int`; `band_for` rejects non-integers; rule edits reject floats and booleans; SQL `CHECK (typeof(...) = 'integer')`; averages use `//` | `tests/architecture/test_no_float_in_domain.py` scans the domain AST for float literals, the `float` name and true division |
| NFR-02 append-only | Insert-only repositories plus abort triggers on every audit table | `tests/architecture/test_append_only.py`, `test_ac05_4_...`, `test_ac08_4_...` |
| NFR-03 no PII in logs | `PiiMaskingFilter` masks emails, phones, PAN-like and Aadhaar-like numbers, Title Case name runs and income and occupation values in messages, and replaces PII-named extras (`full_name`, `email`, `income_band`, `occupation_category` and others) with `***`. Services log only case_id, counts and codes | `tests/unit/test_pii_masking.py`, `test_nfr03_nfr06_logs_are_json_and_free_of_pii` |
| NFR-04 controller boundary | `require_role(...)`, `case_reader` and `case_owner` dependencies; services receive an `Actor` | `tests/architecture/test_controller_boundary.py`, role tests in `tests/ac/` |
| NFR-05 append-only migrations | The runner records each file's SHA-256 and raises `MigrationIntegrityError` when an applied file changes or disappears, which stops startup | `tests/architecture/test_migrations.py` |
| NFR-06 structured logs | `JsonFormatter` writes one JSON object per line with `correlation_id` and `case_id` from context variables; the middleware sets and echoes `X-Correlation-ID` | `test_nfr06_correlation_id_is_set_and_echoed` |
| NFR-07 health | `GET /api/health` returns `{"status":"ok"}`; migrations run in the lifespan before the first request | `test_nfr07_health_is_ok_within_one_second_of_startup` |
| NFR-08 architecture rules as tests | Published rules immutable (repository and trigger), approved case unmodifiable (lifecycle, trigger and every use case), band change requires an override record (trigger), layering (import-linter) | `tests/architecture/` |

## Running

`./start.sh` from `onboardx/` creates `backend/.venv`, installs `backend/requirements.txt`, builds the frontend when `frontend/package.json` exists and `frontend/dist` does not, and serves API and UI on port 8000. `ONBOARDX_DB` overrides the database path (default `backend/data/onboardx.db`). `python -m onboardx.demo_seed` adds five synthetic demo cases.
