# Sprint 02 contract: AI-native engineering substrate

- Goal: the agents, skills, commands, hooks, settings, plugin manifest, MCP, layered CLAUDE.md, SDK automation and CI that every later sprint uses.
- Branch: `sprint/02-substrate`
- Owners: supervising session with doc-writer.

## Scope

`.claude/{agents,skills,commands,hooks}/`, `.claude/settings.json`, `plugin.json` and `.claude-plugin/plugin.json`, `.mcp.json`, `AGENTS.md`, layered CLAUDE.md files, `scripts/agent_sdk_ac_audit.py`, `.gitlab-ci.yml`, `.github/workflows/ci.yml`, `sprint-contracts/`.

The harness agents (planner, implementer, reviewer, security-reviewer, tester, design-critic, ui-designer) are a local stand-in for the Claude Harness Engine plugin, which is not available in this environment. Replace them with the real plugin when it is.

## Out of scope

Backend and frontend code; editing specs or the business case.

## Done when

1. Seven harness agents and at least five project agents exist with valid frontmatter.
2. At least six skills and six commands exist with valid frontmatter.
3. Every hook passes `.claude/hooks/tests/run-hook-tests.sh` on the jq and python3 paths.
4. `claude plugin validate .` passes (warnings allowed).
5. Both CI files parse as YAML; `@playwright/mcp` and the Playwright image are pinned to exact versions.
6. `scripts/agent_sdk_ac_audit.py --dry-run` prints prompt and read-only options.

## Reviewer checks

| Check | How | Evidence expected |
| :-- | :-- | :-- |
| Hooks | `.claude/hooks/tests/run-hook-tests.sh` | `fail=0` |
| Plugin | `claude plugin validate .` | Validation passed |
| YAML | `python3 -c "import yaml; yaml.safe_load(open('.gitlab-ci.yml'))"` | no error |
| TOC | AGENTS.md lists every file in `.claude/` | one row per file |
