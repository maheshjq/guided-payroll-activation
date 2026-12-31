# CLAUDE.md: frontend/

React, TypeScript, Vite. Vitest for unit tests (`npm test`), Playwright for UI tests in `e2e/`. The built app is served by the backend at http://localhost:8000.

- Call only endpoints in `../specs/api_contract.md`, with its field names and error codes. Keep a typed API client in one module.
- Screens by role: prospect (apply, upload, track), analyst workbench, compliance queue and override, admin console and reports.
- Show flags and reasons from the API (UNRECOGNISED_DOCUMENT, DOCUMENT_TYPE_MISMATCH, AMBIGUOUS_CLASSIFICATION, CHECKLIST_INCOMPLETE). Convert basis points to percent only for display.
- Do not log or store PII in the browser beyond the session token. Add `data-testid` attributes for Playwright. Vitest titles start with the AC id.
