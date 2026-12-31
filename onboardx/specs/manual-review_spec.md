# Feature spec: Analyst workbench and compliance manual review

Covers AC-08, the review part of AC-07, and NFR-02 and NFR-08 for decisions. Parent: `app_spec.md`.

## KYC analyst workbench

The analyst sees cases in DOCS_SUBMITTED, SCREENED, CLASSIFIED or MANUAL_REVIEW with documents awaiting review. For each latest document they record VERIFIED or REJECTED. REJECTED requires a reason code: DOC_ILLEGIBLE, DOC_EXPIRED, DOC_MISMATCH or DOC_INCOMPLETE. Each review inserts a document review record (append-only). The analyst may raise a query (free text, at most 500 characters) that appears on the prospect's timeline.

When a case is CLASSIFIED, band LOW, has no screening hit and no ambiguous classification, and every latest document is VERIFIED, the analyst's last verification triggers the decision step, which approves the case (AC-07).

## Decision step

Runs after classification and after each verification on a CLASSIFIED case:

1. Under 18: REJECTED, reason AGE_BELOW_MINIMUM.
2. Any screening hit: MANUAL_REVIEW, reason AML_WATCHLIST_HIT or PEP_MATCH.
3. Any ambiguous classification: MANUAL_REVIEW, reason AMBIGUOUS_CLASSIFICATION.
4. Band MEDIUM or HIGH: MANUAL_REVIEW, reason RISK_BAND_MEDIUM or RISK_BAND_HIGH.
5. Band LOW and all latest documents VERIFIED: APPROVED, then account creation.
6. Otherwise: stay CLASSIFIED and wait.

Every decision inserts a decision record (append-only) with outcome, reason codes, rule version and actor (`system` for automatic decisions).

## Compliance officer override (AC-08)

The compliance queue lists MANUAL_REVIEW cases with their reasons, oldest first. The officer overrides with decision APPROVE or REJECT, a reason code and a comment (10 to 500 characters). Reason codes: CLEARED_FALSE_POSITIVE, RISK_ACCEPTED_EDD, CONFIRMED_WATCHLIST_MATCH, INSUFFICIENT_DOCUMENTATION, POLICY_DECLINE. The override inserts an override audit record (actor, from state, to state, reason code, comment, timestamp), inserts a decision record and moves the case to APPROVED or REJECTED. APPROVE triggers account creation.

The officer may also re-assign the risk band of a non-terminal case through a band override, which inserts its own audit record (see `classification_spec.md`).

Only COMPLIANCE_OFFICER may override; other roles get 403. Overriding a case that is not in MANUAL_REVIEW returns 409 INVALID_ONBOARDING_STATE.

## Acceptance criteria

- AC-08.1 Given a MANUAL_REVIEW case, when a compliance officer approves with CLEARED_FALSE_POSITIVE, then the case is APPROVED, an account is created and one override audit record exists with actor and reason.
- AC-08.2 Given a KYC analyst, when they attempt an override, then the response is 403 and nothing is recorded.
- AC-08.3 Given an APPROVED case, when any override is attempted, then the response is 409.
- AC-08.4 Given an override record, then it cannot be updated or deleted.
- AC-07.1 Given a LOW, no-hit case with all documents VERIFIED, then the case is APPROVED automatically and an account exists.
