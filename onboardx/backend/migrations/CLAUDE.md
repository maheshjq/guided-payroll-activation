# CLAUDE.md: migrations/

Numbered SQL files (`0001_...sql`, `0002_...sql`) applied in order; the runner records each file's SHA-256 and fails startup if an applied file changed (NFR-05).

- Never edit, rename or delete a committed migration. Add the next number. Hook `rules-immutability-check.sh` blocks edits.
- Seeds (checklists, RISK-v1, watchlist, demo staff users) are inserts in migrations.
- Each append-only table gets BEFORE UPDATE and BEFORE DELETE triggers that `RAISE(ABORT, ...)` (NFR-02).
- Integers for all points, thresholds and confidence columns.
