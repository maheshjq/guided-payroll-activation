# AGENTS.md: OnboardX table of contents

The harness foundation agents are a local stand-in for the Claude Harness Engine plugin, to be replaced by the real plugin when available.

## Harness foundation agents (local stand-in)

| Agent | Purpose | Path |
| :-- | :-- | :-- |
| planner | Use at the start of a sprint to turn specs/ into a sprint contract and an ordered task list. | `.claude/agents/planner.md` |
| implementer | Use to generate backend or frontend code for a task in the active sprint contract, strictly from specs/. | `.claude/agents/implementer.md` |
| reviewer | Use at sprint end or on a merge request to check the work against the sprint contract and ACs, including driving the running UI with Playwright MCP. | `.claude/agents/reviewer.md` |
| security-reviewer | Use before merge to check auth boundaries, PII handling, append-only guarantees and secrets. | `.claude/agents/security-reviewer.md` |
| tester | Use to write AC-tagged pytest, Vitest and Playwright tests from the feature specs. | `.claude/agents/tester.md` |
| design-critic | Use to critique OnboardX UI screens for clarity, accessibility and fit with the four roles. | `.claude/agents/design-critic.md` |
| ui-designer | Use to design or adjust React screens and components in frontend/ from the API contract and design-critic feedback. | `.claude/agents/ui-designer.md` |

## Project agents

| Agent | Purpose | Path |
| :-- | :-- | :-- |
| archtest-author-agent | Use to write and maintain architecture tests in backend/tests/architecture/ and the import-linter contracts that enforce NFR-01, NFR-02, NFR-05 and NFR-08. | `.claude/agents/archtest-author-agent.md` |
| audit-tracer-agent | Use to reconstruct and verify the full audit trail of a case (timeline, documents, reviews, screenings, decisions, overrides, notifications) against the specs. | `.claude/agents/audit-tracer-agent.md` |
| compliance-review-agent | Use for the compliance queue, decision overrides and risk-band overrides (AC-08, NFR-08), including the audit records they insert. | `.claude/agents/compliance-review-agent.md` |
| doc-writer | Use to write docs under docs/ (architecture, TDD notes, post-mortems, fix-loop records, knowledge deposits) from specs and code. | `.claude/agents/doc-writer.md` |
| janitor | Use for housekeeping after a sprint: dead code, unused imports, stale TODOs, orphan fixtures and untagged tests, without changing behaviour. | `.claude/agents/janitor.md` |
| kyc-orchestrator-agent | Use when implementing or debugging the case lifecycle service that runs submission, screening, classification and the decision step (AC-04, AC-07, AC-09) in backend/src/onboardx/services/. | `.claude/agents/kyc-orchestrator-agent.md` |
| screening-agent | Use when implementing, testing or explaining AML and PEP watchlist screening (AC-05) and the watchlist admin endpoints. | `.claude/agents/screening-agent.md` |
| state-machine-validator-agent | Use to audit code, tests or a diff for illegal case state transitions and terminal-state mutations (AC-04, NFR-08). | `.claude/agents/state-machine-validator-agent.md` |

## Skills

| Skill | Purpose | Path |
| :-- | :-- | :-- |
| audit-tracer | Reconstruct the audit trail of one OnboardX case from the SQLite database and check it is complete and append-only. | `.claude/skills/audit-tracer/SKILL.md` |
| checklist-resolver | Work out which OnboardX checklist items a product needs, which document types satisfy each, and whether a case can be submitted. | `.claude/skills/checklist-resolver/SKILL.md` |
| document-classifier-stub | Predict the OnboardX stub classifier's result (type, recognised, confidence in basis points, flags) for an uploaded filename and checklist item. | `.claude/skills/document-classifier-stub/SKILL.md` |
| pii-log-auditor | Find places where OnboardX code or captured logs could emit PII (NFR-03). | `.claude/skills/pii-log-auditor/SKILL.md` |
| risk-classifier | Compute an OnboardX RISK-v1 score and band by hand from age, income band, occupation and geography, and check a test's expected band. | `.claude/skills/risk-classifier/SKILL.md` |
| state-machine-validator | Check a sequence of OnboardX case states or a code path against the allowed lifecycle transitions (AC-04) and terminal-state rules (NFR-08). | `.claude/skills/state-machine-validator/SKILL.md` |
| watchlist-matcher | Apply the OnboardX AML and PEP name-matching rule (SCR-EXACT-v1, SCR-TOKENSET-v1) by hand to a name against the seeded watchlist. | `.claude/skills/watchlist-matcher/SKILL.md` |

## Commands

| Command | Purpose | Path |
| :-- | :-- | :-- |
| /ac-coverage | List every AC-NN in specs/ and the tests tagged with it; flag ACs with no test. | `.claude/commands/ac-coverage.md` |
| /fix-loop | Self-healing loop: detect a failure, reproduce, fix, validate, record under docs/fix-loops/. | `.claude/commands/fix-loop.md` |
| /new-rule-version | Draft a new risk rule version (copy of the active one) with changed points or thresholds, and the tests that prove AC-06.6. | `.claude/commands/new-rule-version.md` |
| /screen-name | Dry-run the OnboardX watchlist rule on a name using the spec (no database, no API). | `.claude/commands/screen-name.md` |
| /sprint-review | Review the current sprint against its contract and write specs/reviews/. | `.claude/commands/sprint-review.md` |
| /sprint-start | Start a sprint: create the branch and contract, then plan tasks. | `.claude/commands/sprint-start.md` |
| /verify-immutability | Run the architecture tests that prove published rules, approved cases, band overrides and append-only tables are immutable (NFR-02, NFR-05, NFR-08). | `.claude/commands/verify-immutability.md` |

## Hooks

Wired in `.claude/settings.json` and, for plugin use, `.claude/hooks/hooks.json`. Tests: `.claude/hooks/README.md`.

| Hook | Event | Purpose | Path |
| :-- | :-- | :-- | :-- |
| session-start-context.sh | SessionStart | Prints the active sprint contract (harness base hook). | `.claude/hooks/session-start-context.sh` |
| pii-redaction-check.sh | PreToolUse Write, Edit | Blocks logger or print calls with PII fields in backend/src (NFR-03). | `.claude/hooks/pii-redaction-check.sh` |
| rules-immutability-check.sh | PreToolUse Write, Edit, Bash | Blocks edits to committed migrations and UPDATE or DELETE on published rules and append-only tables (NFR-02, NFR-05). | `.claude/hooks/rules-immutability-check.sh` |
| role-boundary-check.sh | PreToolUse Write, Edit | Blocks API routes without require_role or a prospect-token dependency (NFR-04). | `.claude/hooks/role-boundary-check.sh` |
| float-guard.sh | PreToolUse Write, Edit | Blocks float in backend/src/onboardx/domain (NFR-01). | `.claude/hooks/float-guard.sh` |
| ac-tag-check.sh | PostToolUse Write, Edit | Warns when a test file in tests/ac has no AC-NN marker. | `.claude/hooks/ac-tag-check.sh` |
| stop-test-gate.sh | Stop | Asks once to run the tests when source changed (harness base hook). | `.claude/hooks/stop-test-gate.sh` |

## Other substrate

| Item | Purpose | Path |
| :-- | :-- | :-- |
| Plugin manifest | Packages this substrate as onboardx-substrate | `plugin.json`, `.claude-plugin/plugin.json` |
| MCP servers | Playwright MCP for the reviewer | `.mcp.json` |
| SDK audit | Read-only AC coverage audit with the Claude Agent SDK | `scripts/agent_sdk_ac_audit.py` |
| CI | GitLab and GitHub pipelines with Claude review | `.gitlab-ci.yml`, `.github/workflows/ci.yml` |
| Sprint contracts | One contract per sprint | `sprint-contracts/` |

## CLAUDE.md files

- [`CLAUDE.md`](CLAUDE.md)
- [`backend/CLAUDE.md`](backend/CLAUDE.md)
- [`backend/migrations/CLAUDE.md`](backend/migrations/CLAUDE.md)
- [`backend/src/onboardx/api/CLAUDE.md`](backend/src/onboardx/api/CLAUDE.md)
- [`backend/src/onboardx/domain/CLAUDE.md`](backend/src/onboardx/domain/CLAUDE.md)
- [`backend/src/onboardx/repositories/CLAUDE.md`](backend/src/onboardx/repositories/CLAUDE.md)
- [`backend/src/onboardx/services/CLAUDE.md`](backend/src/onboardx/services/CLAUDE.md)
- [`backend/tests/CLAUDE.md`](backend/tests/CLAUDE.md)
- [`frontend/CLAUDE.md`](frontend/CLAUDE.md)
- [`frontend/e2e/CLAUDE.md`](frontend/e2e/CLAUDE.md)
- [`specs/CLAUDE.md`](specs/CLAUDE.md)
