# CLAUDE.md: specs/

The source of truth (Spec-Is-Truth). Code, tests and UI follow these files.

- `app_spec.md` is the root spec: roles, lifecycle (AC-04), NFR-01 to NFR-08, AC index. Feature specs refine it; `api_contract.md` is the HTTP contract both backend and frontend obey.
- Acceptance criteria are written `AC-NN.M Given ... then ...`. Keep identifiers stable; never renumber. Add new criteria with the next free sub-number.
- Change a spec only when asked, in its own commit, before regenerating code. Record the reason in the commit message.
- `reviews/` holds reviewer verdicts (`sprint-NN-review.md`). Only the reviewer agent writes there.
- Synthetic data only: watchlist names and fixtures here are fictitious.
