# CLAUDE.md: services/

Use cases and transactions: lead registration, upload, submit (screening, classification, decision step), analyst review, compliance override, band override, admin, reports.

- All state changes go through the single lifecycle transition function in `specs/app_spec.md` section 4; each writes a timeline event and EMAIL and SMS notifications (AC-09.2).
- Follow the decision-step order in `specs/manual-review_spec.md`.
- One transaction per use case; insert-only writes for documents, screenings, decisions, overrides and notifications (NFR-02).
- Receive an actor (role, username or case_id); check case ownership for prospects.
- Call `repositories` and `domain`; never import `api`. Log case_id and counts only.
