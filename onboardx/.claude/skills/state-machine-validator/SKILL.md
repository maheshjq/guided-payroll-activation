---
name: state-machine-validator
description: Check a sequence of OnboardX case states or a code path against the allowed lifecycle transitions (AC-04) and terminal-state rules (NFR-08). Use when writing transition code or tests.
---

# State machine validator

Source: `specs/app_spec.md` section 4.

## Allowed transitions

| From | To | Trigger |
| :-- | :-- | :-- |
| INITIATED | DOCS_SUBMITTED | submit with checklist complete |
| DOCS_SUBMITTED | SCREENED | screening |
| SCREENED | CLASSIFIED | classification |
| CLASSIFIED | APPROVED | LOW, no hit, all latest documents VERIFIED |
| CLASSIFIED | MANUAL_REVIEW | hit, MEDIUM or HIGH, ambiguous classification |
| CLASSIFIED | REJECTED | age below 18 |
| MANUAL_REVIEW | APPROVED | compliance override APPROVE |
| MANUAL_REVIEW | REJECTED | compliance override REJECT |

## Procedure

1. Write the observed sequence, for example INITIATED, DOCS_SUBMITTED, SCREENED, CLASSIFIED, APPROVED.
2. Check each adjacent pair against the table. Any other pair must raise `InvalidOnboardingStateException` (409 INVALID_ONBOARDING_STATE).
3. Check the trigger: the guard condition in the table must hold at that moment (use `risk-classifier`, `watchlist-matcher`, `document-classifier-stub`).
4. After APPROVED or REJECTED no further transition, document upload, band override or decision may occur.
5. Each transition must produce one timeline event and two CASE_STATE_CHANGED notifications (EMAIL, SMS); the five-state happy path therefore yields 4 transitions and 8 notifications (AC-09.2).
6. In code, grep for direct writes to the state column (`state =`, `UPDATE cases SET state`) outside the single transition function; each is a finding.
