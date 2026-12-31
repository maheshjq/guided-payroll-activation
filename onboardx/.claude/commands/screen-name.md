---
description: Dry-run the OnboardX watchlist rule on a name using the spec (no database, no API).
argument-hint: "<full name>"
allowed-tools: Read
---

Screen the name `$ARGUMENTS` using the `watchlist-matcher` skill and the seed watchlist in `specs/screening_spec.md`.

Show: the normalised name and tokens; for each watchlist entry the normalised name, whether exact or token-set matched, and why; the final hits with entry_id, list_type, rule reference and reason code; and the resulting decision-step outcome (MANUAL_REVIEW if any hit). Treat the input as synthetic test data and do not write it to any file.
