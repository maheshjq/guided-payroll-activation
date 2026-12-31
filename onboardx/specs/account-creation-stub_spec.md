# Feature spec: Account creation stub and notifications

Covers AC-07 (account creation) and AC-09 (notifications). Parent: `app_spec.md`.

## Account creation stub

On entering APPROVED, the system creates exactly one stubbed account: account_number `OBXA` plus ten digits (sequential, zero-padded), product, case_id and created_at. No core-banking call is made. Creating a second account for the same case is impossible (unique constraint). The prospect sees the account number on their case.

## Notifications stub

Every state transition inserts a notification into an outbox: case_id, channel (EMAIL and SMS, one row each), template code (for example `CASE_STATE_CHANGED`), the new state and created_at. Nothing is sent. The prospect can list their notifications. Notification bodies hold no PII beyond the case_id; the contact details used are referenced, not copied.

Analyst queries and document rejections also notify the prospect (templates `QUERY_RAISED` and `DOCUMENT_REJECTED`).

## Acceptance criteria

- AC-07.2 Given an APPROVED case, then exactly one account exists for it with an account_number matching `^OBXA\d{10}$`.
- AC-09.2 Given a case that moved INITIATED, DOCS_SUBMITTED, SCREENED, CLASSIFIED, APPROVED, then the outbox holds a CASE_STATE_CHANGED notification for each of the four transitions on each channel.
- AC-09.3 Given a document rejection, then a DOCUMENT_REJECTED notification exists.
