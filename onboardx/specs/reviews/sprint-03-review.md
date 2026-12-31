# Sprint 03 review: frontend

Produced by a headless Claude Code reviewer run (`claude -p`, project `.mcp.json` with Playwright MCP, 90 turns, about $0.67). The reviewer's Write call was refused by its permission rule, so the supervising session saved its returned text here unchanged. Evidence screenshots: `sprint-03-evidence/`.

CHANGES REQUESTED: the live flows pass, but done-when item 2 (no Playwright test titled AC-04) is not met and item 4 (design-critic report) has no evidence.

Reviewer: OnboardX reviewer, sprint 03 (frontend). Date: 2026-12-31. Scope: `reviewer.md` steps 3 to 5.

## Gates

The supervising session ran these from a clean environment, and I did not re-run them. Backend: 261 passed, coverage 96%, lint-imports 3 kept and 0 broken. Frontend: 65 Vitest tests passed, build ok, 17 Playwright tests passed including snapshot comparison.

## Checks

| Check | Result | Evidence |
| :-- | :-- | :-- |
| AC coverage | Pass | AC-01 to AC-10 each have at least one `mark.ac` test in `backend/tests/` (sub-criteria not checked). |
| AC-01.1 register | Pass | "Application started", `OBX-000006`, checklist of ID proof, Address proof, Photograph. |
| AC-02.1 missing photograph | Pass | "Checklist incomplete. Missing: PHOTOGRAPH"; state stayed Initiated. |
| AC-03.2 `holiday_photo.png` | Pass | UNRECOGNISED, 0%, flag UNRECOGNISED_DOCUMENT, replacement requested. |
| AC-05.1 watchlist name | Pass | `OBX-000007` reached Manual review with AML_WATCHLIST_HIT; hit WL-0001, SANCTIONS, SCR-EXACT-v1. |
| AC-07.1 automatic approval | Pass | `OBX-000006` (LOW, score 20) waited in Classified, then became Approved with `OBXA0000000003` after all three documents were verified. |
| AC-08.1 compliance approval | Pass | CLEARED_FALSE_POSITIVE approval gave `OBXA0000000002` and one override record with actor and comment. |
| AC-10.3 analyst and reports | Pass | `/reports` showed "Access denied". I did not call the API live; `test_ac10_3_non_admin_staff_get_403` asserts the 403. |
| Contract use | Pass | No endpoint in `client.ts` is missing from `api_contract.md`. |
| Tests titled AC-01 to AC-10 | Fail | No title in `frontend/e2e/*.spec.ts` starts with AC-04. |
| No HIGH accessibility issue | Not verified | I found no design-critic report in `docs/`, `specs/` or `sprint-contracts/`. |

Screenshots for AC-02.1, AC-03.2, AC-05.1 and AC-08.1 are in `specs/reviews/sprint-03-evidence/`.

## Required changes

1. Add a Playwright test titled `AC-04 ...` covering the lifecycle as the UI shows it, such as timeline order and no override on an approved case.
2. Run design-critic on the sprint 03 screens, record the findings under `specs/reviews/`, and fix any HIGH issue.

## Minor observations (non-blocking)

1. An automatically approved case shows "None" under Decision where the reason list is empty.
2. Staff case detail shows raw codes such as `10L_TO_25L` and `DOMESTIC_METRO`.
3. The product list shows "Nre" instead of "NRE".

## Side effects

The walk added two synthetic cases, `OBX-000006` and `OBX-000007`, to the demo data and approved both.
