# Sprint 06 contract: clean-install verification (fix loop FL-002)

- Goal: the full suite passes from a clean environment, as CI will run it.
- Branch: `sprint/06-fresh-install-fix`; base: `claude/capstone-bc-019-onboardx`.
- Done when: fresh venv and fresh npm ci give green backend, unit and Playwright suites; CI files install the package.
- Result: met: 261 backend (96%), 65 unit, 17 Playwright. Trace: `docs/fix-loops/FL-002-fresh-install-import-linter.md`.
