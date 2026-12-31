# CLAUDE.md: frontend/e2e/

Playwright UI tests against the running app (`./start.sh`). Each test title starts with its AC id, for example `test("AC-05 sanctions hit goes to manual review", ...)`.

- Use synthetic data from the specs: watchlist names in `specs/screening_spec.md`, fixture files from `backend/seed/fixtures/`, demo staff logins in `specs/api_contract.md`.
- Each test registers its own lead so tests are independent.
- Prefer `getByTestId` and roles over CSS selectors. Keep snapshots small and stable (mask timestamps and case ids).
- The reviewer agent replays the same flows through Playwright MCP; keep the flows in this folder and the reviewer's list in step.
