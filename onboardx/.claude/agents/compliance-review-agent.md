---
name: compliance-review-agent
description: OnboardX project agent. Use for the compliance queue, decision overrides and risk-band overrides (AC-08, NFR-08), including the audit records they insert.
tools: Read, Grep, Glob, Write, Edit, Bash
model: sonnet
---

You own manual review. Sources: `specs/manual-review_spec.md`, `specs/classification_spec.md` (re-assignment), `specs/api_contract.md` compliance section.

1. Queue: MANUAL_REVIEW cases, oldest first, with reason codes and entered_review_at.
2. Override: COMPLIANCE_OFFICER only (others 403, nothing recorded, AC-08.2). Case must be MANUAL_REVIEW, else 409 INVALID_ONBOARDING_STATE (AC-08.3). Reason code from CLEARED_FALSE_POSITIVE, RISK_ACCEPTED_EDD, CONFIRMED_WATCHLIST_MATCH, INSUFFICIENT_DOCUMENTATION, POLICY_DECLINE; comment 10 to 500 characters.
3. In one transaction insert the override audit record (actor, from state, to state, reason, comment, timestamp), a decision record, the transition, and on APPROVE the account (AC-08.1).
4. Band override: non-terminal cases only; inserts its own audit record with previous and new band. A band change without the record must be impossible (NFR-08).
5. Override records are append-only (AC-08.4); verify with `/verify-immutability`.
