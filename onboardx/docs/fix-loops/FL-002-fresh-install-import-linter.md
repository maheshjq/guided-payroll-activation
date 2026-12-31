# FL-002: Layer check failed on a fresh install

- Date: 2026-12-31
- Detected by: supervising session (reviewer role), re-running the suite from a clean virtualenv after merging sprints 01 to 03
- Branch: `sprint/06-fresh-install-fix`, merged with `--no-ff`
- Rules involved: NFR-08 (architecture rules as tests), CI item 9 (passing build)

## 1. Detect

The backend agent reported 261 passing tests. The reviewer did not take that on trust and rebuilt the environment from scratch: `python3 -m venv .venv && pip install -r requirements-dev.txt && pytest`. One test failed: `tests/architecture/test_import_contracts.py::test_arch_import_linter_contracts_are_kept`, and `lint-imports` printed "Could not find package 'onboardx' in your Python path."

## 2. Reproduce and diagnose (environment first)

The difference was the environment, not the code. The agent's virtualenv contained `__editable__.onboardx-0.1.0.pth`: it had run `pip install -e .` once, by hand. Nothing in `requirements-dev.txt`, `start.sh`, `.gitlab-ci.yml` or the GitHub workflow does that, so every clean machine, including CI, would fail. pytest itself passed because `pyproject.toml` sets `pythonpath = ["src"]`; import-linter does not read that setting.

## 3. Fix

- The architecture test now passes `PYTHONPATH=src` to the `lint-imports` subprocess, so it no longer depends on an editable install.
- Both CI files install the package (`pip install -e .`) before running `lint-imports`.
- `CLAUDE.md` (root) and `backend/CLAUDE.md` give the command as `PYTHONPATH=src lint-imports`.

## 4. Validate

From the clean virtualenv: 261 passed, coverage 96%, `lint-imports` 3 kept, 0 broken. Both CI files still parse. Frontend from a clean `npm ci`: 65 unit tests, build, and 17 Playwright tests passed.

## 5. Deposit

KD-003: a generator's "all green" is evidence from its own environment only. Verify on a clean install before merge; encoded in the reviewer agent's checklist.
