---
name: audit-tracer
description: Reconstruct the audit trail of one OnboardX case from the SQLite database and check it is complete and append-only. Use for audits, AC-09.2 checks and incident analysis.
---

# Audit tracer

Sources: `specs/app_spec.md` (NFR-02, NFR-06), `specs/manual-review_spec.md`, `specs/account-creation-stub_spec.md`.

## Procedure

1. Locate the local synthetic database (path from `backend/CLAUDE.md`; never a production copy).
2. Query read-only (`sqlite3 -readonly`) for one case_id, selecting ids, codes and timestamps only, never name, email, phone, date_of_birth, income_band or occupation_category:
   - timeline events (from, to, actor, at)
   - documents and document reviews
   - screening results (hits, rule reference)
   - risk classification (score, band, rule_version)
   - decisions (outcome, reason codes, rule_version, actor)
   - overrides and band overrides
   - notifications (channel, template, state)
   - account
3. Merge by timestamp into one table.
4. Check: each STATE_CHANGED has two notifications; each MANUAL_REVIEW exit has an override and a decision; APPROVED has exactly one account; any band change has a band override record; rule_version equals the version active at classification time (AC-06.6).
5. Confirm triggers exist: `SELECT name FROM sqlite_master WHERE type='trigger'` should list an UPDATE and a DELETE abort trigger for each append-only table.
6. Report the merged trail and a gap list.
