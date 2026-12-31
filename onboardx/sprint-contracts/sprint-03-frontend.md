# Sprint 03 contract: frontend

- Goal: a React and TypeScript UI for all four roles that drives the full onboarding flow through the API contract.
- Branch: `sprint/03-frontend`
- Owners: ui-designer, implementer, tester, design-critic, reviewer.

## Scope

`frontend/`: Vite app, typed API client, screens for prospect (apply, upload, re-upload, track, notifications), analyst workbench, compliance queue and override, admin console (checklists, rule versions, watchlist, users) and reports; Vitest unit tests; Playwright tests in `frontend/e2e/` with `@playwright/test` pinned to 1.66.1 to match the CI image.

## Out of scope

Backend behaviour changes (raise them as spec questions), styling frameworks beyond what the build needs.

## Done when

1. `npm test` and `npm run build` pass.
2. Playwright tests titled `AC-01` to `AC-10` cover the UI flows and pass against `./start.sh`.
3. The reviewer's Playwright MCP walk (see `.claude/agents/reviewer.md`) passes with snapshots.
4. design-critic reports no HIGH accessibility issue.

## Reviewer checks

| Check | How | Evidence expected |
| :-- | :-- | :-- |
| Unit tests | `npm test` | pass summary |
| UI tests | `npx playwright test` | pass summary |
| Live flow | Playwright MCP walk of AC-01.1, AC-02.1, AC-03.2, AC-05.1, AC-08.1, AC-10.3 | snapshots |
| Contract use | grep API client for endpoints not in `specs/api_contract.md` | none |
