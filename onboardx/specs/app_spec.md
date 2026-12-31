# OnboardX: Application Specification (root spec)

Business case: BC-AINE-019, Customer Onboarding and KYC Platform. Synthetic data only.

This is the root specification. Per-feature specifications refine it. When a spec and the code disagree, the spec wins (Spec-Is-Truth Rule): change the spec deliberately, then regenerate the code.

## 1. Purpose

Cut retail onboarding turnaround from seven days to under one hour with a digital pipeline: lead capture, KYC document submission, stubbed document classification, AML and PEP screening, versioned risk classification, analyst verification, compliance-officer review and stubbed account creation.

## 2. Roles

| Role | Code | Can do |
| :-- | :-- | :-- |
| Prospect | PROSPECT | Register a lead, upload and re-upload documents, submit, track own case only |
| KYC analyst | KYC_ANALYST | Review submitted documents (VERIFIED or REJECTED with reason), raise queries |
| Compliance officer | COMPLIANCE_OFFICER | Work the MANUAL_REVIEW queue, override decisions, override risk bands, all with audit |
| Admin | ADMIN | Manage checklists, rule versions, watchlist and users; view reports |

Roles are separated at the controller layer (NFR-04). A prospect holds a case-scoped token issued at lead registration. Staff log in with seeded demo credentials.

## 3. Products and checklists

| Product | Required checklist items |
| :-- | :-- |
| SAVINGS | ID_PROOF, ADDRESS_PROOF, PHOTOGRAPH |
| CURRENT | ID_PROOF, ADDRESS_PROOF, PHOTOGRAPH, BUSINESS_PROOF |
| NRE | ID_PROOF, ADDRESS_PROOF, PHOTOGRAPH, PASSPORT, OVERSEAS_ADDRESS_PROOF |

Checklists are versioned and seeded by migration. Detail: `document-checklist_spec.md`.

## 4. Lifecycle (AC-04)

```mermaid
stateDiagram-v2
    [*] --> INITIATED
    INITIATED --> DOCS_SUBMITTED: submit (checklist complete)
    DOCS_SUBMITTED --> SCREENED: AML and PEP screening
    SCREENED --> CLASSIFIED: risk classification
    CLASSIFIED --> APPROVED: LOW, no hit, all documents VERIFIED
    CLASSIFIED --> MANUAL_REVIEW: hit, MEDIUM or HIGH, ambiguous classification
    CLASSIFIED --> REJECTED: ineligible (age below 18)
    MANUAL_REVIEW --> APPROVED: compliance override
    MANUAL_REVIEW --> REJECTED: compliance override
    APPROVED --> [*]
    REJECTED --> [*]
```

Any other transition raises `InvalidOnboardingStateException` (HTTP 409, error code `INVALID_ONBOARDING_STATE`). APPROVED and REJECTED are terminal; an approved case cannot be modified (NFR-08).

Submission runs screening and classification in one service call: DOCS_SUBMITTED, then SCREENED, then CLASSIFIED, then the decision step. A LOW-risk case with no hit waits in CLASSIFIED until every current document is VERIFIED; the analyst's last verification triggers the decision. A REJECTED document keeps the case in CLASSIFIED and the prospect re-uploads without restarting the case (AC-09).

## 5. Feature specifications

| Spec | Covers |
| :-- | :-- |
| `lead-capture_spec.md` | AC-01 |
| `document-checklist_spec.md` | AC-02, AC-09 (re-upload) |
| `document-classification-stub_spec.md` | AC-03 |
| `screening_spec.md` | AC-05 |
| `classification_spec.md` | AC-06 |
| `manual-review_spec.md` | AC-08, AC-04 overrides |
| `account-creation-stub_spec.md` | AC-07, AC-09 (notifications) |
| `reports_spec.md` | AC-10 |
| `api_contract.md` | HTTP contract shared by backend and frontend |

## 6. Non-functional requirements

| ID | Requirement | How it is met |
| :-- | :-- | :-- |
| NFR-01 | Thresholds and weights are integers, never floats | Integer points; confidence in basis points (0 to 10000) |
| NFR-02 | KYC documents, screening results, decisions and overrides are append-only | Insert-only repositories plus SQLite triggers that abort UPDATE and DELETE |
| NFR-03 | PII never logged in plaintext | Logging filter masks names, email, phone, PAN, Aadhaar, income, occupation |
| NFR-04 | Authentication boundary at the controller layer; roles separated | FastAPI dependencies `require_role(...)`; services receive an actor, never a token |
| NFR-05 | Database, rule and watchlist migrations are append-only | Numbered SQL migrations with recorded SHA-256; a changed applied migration fails startup |
| NFR-06 | Structured JSON logs with correlation ID and case_id | Middleware sets `X-Correlation-ID`; JSON formatter |
| NFR-07 | Health endpoint returns 200 within 1 second of startup | `GET /api/health` |
| NFR-08 | Architecture rules as tests | Tests: published rules immutable, approved case unmodifiable, band reassignment needs an override record, layering |

## 7. Architecture constraints

Layers: `api` (controllers) → `services` → `repositories` → `domain`. Domain is pure: no I/O, no imports from other layers. Enforced by import-linter and tests in `backend/tests/architecture/`.

## 8. Acceptance criteria index

AC-01 to AC-10 as stated in the business case, refined in the feature specs. Every AC has at least one test whose name or marker carries its identifier (for example `test_ac01_...` and `@pytest.mark.ac("AC-01")`, or a Playwright title starting `AC-01`).

## 9. Out of scope

Real OCR, CKYC or e-KYC, video KYC and liveness, e-sign, real core-banking account creation, production deployment and secret management.
