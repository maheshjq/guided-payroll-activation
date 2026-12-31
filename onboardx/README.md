# OnboardX: Customer Onboarding and KYC Platform

Capstone BC-AINE-019. A digital onboarding pipeline: lead capture, checklist-driven KYC document upload, stubbed classification, AML and PEP screening, versioned risk classification, analyst verification, compliance-officer override with audit, stubbed account creation, admin console and reports. All data is synthetic.

## Quick start

Requirements: Python 3.13, Node 22 and npm.

```bash
./start.sh
```

This creates `backend/.venv`, installs the backend, builds the UI if needed, applies the migrations and seed data (product checklists, the RISK-v1 rule version, the watchlist and the demo staff users) and serves the UI and API at http://localhost:8000.

To add synthetic demo cases for the reports and queues, run this in a second terminal while the server runs:

```bash
PYTHONPATH=backend/src backend/.venv/bin/python -m onboardx.demo_seed
```

Demo staff logins (synthetic): `analyst` / `analyst123`, `compliance` / `compliance123`, `admin` / `admin123`. A prospect needs no login: register a lead from the landing page. To upload documents without real files, use the sample-documents helper on the upload page; it creates files named after the classifier fixtures (`pan_card.pdf`, `utility_bill.pdf`, `photograph.jpg` and others).

## Tests

```bash
cd backend && .venv/bin/python -m pytest --cov=onboardx --cov-report=xml:coverage.xml
```

```bash
cd backend && PYTHONPATH=src .venv/bin/lint-imports
```

```bash
cd frontend && npm ci && npm test && npm run coverage
```

```bash
cd frontend && npx playwright test --trace off
```

## Where things are

| Path | Contents |
| :-- | :-- |
| `docs/business-case.md` | Problem, users, success metrics, domain rules, value proposition |
| `specs/` | Root spec, eight feature specs with AC-NN criteria, API contract, evaluator reviews |
| `docs/architecture.md`, `docs/tdd.md` | Layered architecture with diagrams; TDD approach with a worked AC-06 example |
| `backend/` | FastAPI, SQLite; layers `api`, `services`, `repositories`, `domain`, plus `infra` |
| `frontend/` | React, TypeScript, Vite; Vitest unit tests; Playwright tests and snapshots in `e2e/` |
| `.claude/`, `AGENTS.md` | Agents, skills, commands, hooks and settings; AGENTS.md is the table of contents |
| `plugin.json`, `.claude-plugin/`, `.mcp.json` | Project plugin manifest and Playwright MCP configuration |
| `scripts/agent_sdk_ac_audit.py` | Claude Agent SDK script that audits AC coverage |
| `sprint-contracts/`, `specs/reviews/` | Sprint contracts and reviewer outputs |
| `docs/fix-loops/`, `docs/debugging/`, `docs/knowledge-deposits.md` | Fix-loop traces, post-mortems and encoded lessons |
| `.gitlab-ci.yml`, `.github/workflows/ci.yml` | CI pipelines with Claude Code review wired in |
| `RECAP.md` | Learning and tracing log of how this was built |

## Known limitations

- The Claude Harness Engine plugin the brief requires was not available. `.claude/agents/` holds a clearly labelled local stand-in with the same seven roles.
- The CI pipelines have not run: this folder sits inside a host repository, and GitLab and GitHub read CI files only at a repository's root. Move the folder to its own repository to activate them.
- PR history is represented by `git merge --no-ff` merges of sprint branches into the integration branch, not by hosted merge requests.
