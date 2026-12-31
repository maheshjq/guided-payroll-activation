# CLAUDE.md: backend/

Python 3.13, FastAPI, SQLite. Package `src/onboardx/`, layers `api` → `services` → `repositories` → `domain` (each has its own CLAUDE.md). `infra/` holds settings, database connection, logging and migration runner.

- Run tests: `python -m pytest -q`; layers: `PYTHONPATH=src lint-imports` (or `pip install -e .` once); both must pass before a hand-off.
- Specs win over code. Read the feature spec and `../specs/api_contract.md` before changing behaviour.
- Integers for points, thresholds, scores, confidence (basis points) and durations (NFR-01).
- Logs are structured JSON with correlation_id and case_id; never PII (NFR-03, NFR-06). Hook `pii-redaction-check.sh` blocks offenders.
- The local database is synthetic and disposable; never point at real data.
