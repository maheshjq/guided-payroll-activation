# Feature spec: Reports and admin console

Covers AC-10 and the admin console. Parent: `app_spec.md`.

## Reports (ADMIN only)

`GET /api/reports/summary` returns, computed from the timeline (all durations in whole seconds, integers):

- tat_by_product: for each product, count of decided cases and average seconds from INITIATED to APPROVED or REJECTED.
- funnel: for each state, the number of cases that ever reached it.
- manual_review_backlog: count of cases now in MANUAL_REVIEW and the age in seconds of the oldest.
- avg_time_per_stage: for each transition pair (for example INITIATED to DOCS_SUBMITTED), average seconds.
- top_rejection_reasons: reason codes on REJECTED decisions and document rejections, with counts, highest first, at most five.
- dropped_leads: count of cases still INITIATED more than 72 hours after creation.

Averages use integer division.

## Admin console (ADMIN only)

- Checklists: list versions; publish a new version per product (insert only).
- Rule versions: list; create a DRAFT (copy of the active version); edit a DRAFT; publish a DRAFT. Published versions are read-only.
- Watchlist: list; add an entry (insert only).
- Users: list staff users; create a staff user with role KYC_ANALYST, COMPLIANCE_OFFICER or ADMIN.

## Acceptance criteria

- AC-10.1 Given one approved SAVINGS case and one in MANUAL_REVIEW, then funnel counts INITIATED 2, APPROVED 1, MANUAL_REVIEW 1, and backlog count is 1.
- AC-10.2 Given a rejected case with reason POLICY_DECLINE, then top_rejection_reasons includes POLICY_DECLINE with count 1.
- AC-10.3 Given a non-admin token, then the reports endpoint returns 403.
- AC-10.4 Given a case INITIATED 73 hours ago, then dropped_leads counts it.
