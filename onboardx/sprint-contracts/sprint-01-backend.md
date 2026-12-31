# Sprint 01 contract: backend

- Goal: a working FastAPI backend that meets AC-01 to AC-10 and NFR-01 to NFR-08 through the API contract.
- Branch: `sprint/01-backend`
- Owners: implementer, tester, kyc-orchestrator-agent, screening-agent, compliance-review-agent, archtest-author-agent.

## Scope

`backend/` only: `src/onboardx/{api,services,repositories,domain,infra}/`, `migrations/*.sql` (schema, triggers, seeds), `seed/fixtures/`, `tests/{unit,architecture,ac}/`, import-linter contracts, `requirements-dev.txt`, `start.sh` serving the API.

## Out of scope

Frontend, CI execution, real OCR, real screening sources, deployment.

## Done when

1. `cd backend && python -m pytest -q` passes and `lint-imports` passes.
2. Every AC-01 to AC-10 sub-criterion has a test named `test_acNN_M_...` with `@pytest.mark.ac("AC-NN")` (`/ac-coverage` shows no MISSING backend items).
3. Architecture tests prove: published rules immutable, approved case unmodifiable, band change needs override record, append-only triggers on every audit table, migration checksum check, no float in domain.
4. `GET /api/health` returns 200 within one second of startup (NFR-07).
5. No PII in captured logs during the AC suite (`pii-log-auditor`).

## Reviewer checks

| Check | How | Evidence expected |
| :-- | :-- | :-- |
| Test suite green | `python -m pytest -q` | pass summary |
| Layering | `lint-imports` | contracts kept |
| Immutability | `/verify-immutability` | all pass |
| AC coverage | `/ac-coverage` or `scripts/agent_sdk_ac_audit.py` | 0 backend MISSING |
| RISK-v1 numbers | `risk-classifier` against AC-06 tests | scores 25, 55, 70 |
| Auth | security-reviewer | no HIGH findings |
