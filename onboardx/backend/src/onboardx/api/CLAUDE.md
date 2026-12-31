# CLAUDE.md: api/ (controllers)

FastAPI routers only. Parse and validate requests, resolve the actor, call one service, map results and domain errors to the shapes in `specs/api_contract.md`.

- Every route depends on `require_role(...)` or the prospect-token dependency (NFR-04); public routes are only health, products, auth/login and POST leads. Hook `role-boundary-check.sh` enforces this.
- Pass services an actor object, never the token.
- Map errors exactly: `InvalidOnboardingStateException` → 409 INVALID_ONBOARDING_STATE, `PublishedRuleImmutableError` → 409 RULE_VERSION_IMMUTABLE, incomplete checklist → 422 CHECKLIST_INCOMPLETE with `details.missing_items`, other case → 403 FORBIDDEN.
- No SQL and no business rules here; import from `services` only.
