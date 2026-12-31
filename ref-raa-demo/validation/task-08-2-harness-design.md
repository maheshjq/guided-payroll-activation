# Task 8.2 — Engineering Harness Detailed Design and Specifications (session response, preserved)

| Attribute | Value |
|---|---|
| Task | Task 08 — Engineering Harness: Rules, Skills, Hooks and Plugins; activity 8.2 (detailed design and specifications) |
| Status | DRAFT — historical evidence for human review. The design is not accepted or approved. Not VALIDATED or APPROVED (README §3). |
| Original date | 2026-12-03 (response timestamp 2026-12-03T10:55:03.795Z) |
| Recorded | 2026-12-03 under AUTH-039 (decision HRD-026) |
| Original authorisation | The reviewer's pasted Task 8.2 brief (2026-12-03): read-only inspection, response-only design. Recorded retrospectively in HRD-026 and AUTH-039. |
| Source | Claude Code session transcript `4110c889-b344-4d88-9f9b-25d5e1f192ac.jsonl`, assistant message `663dcae4-337d-417d-a07d-103455142813` (kept outside the repository, under the user's Claude Code project folder) |
| Body integrity | SHA-256 of the body below (UTF-8, from the line after the marker comment to the end of the file, excluding the single final newline added when saving): `1389b076eea67416b04fa581ea0f2a58ad1464d6db8c1473428303143a472517` |
| Prepared by | Claude Code (AI-assisted, for human review) |

**How to read this file.** Everything below the marker is the 2026-12-03 response, reproduced unchanged, including its opening progress sentence. The labels in it (D, RL, SK, HK, PL, LP, CTRL, HD) are local to that response. Later corrections are **not** made in place. Known later developments:

- The response says Task 8.2 was authorised in chat only and not recorded. It is now recorded retrospectively (HRD-026, AUTH-039).
- HD-01 to HD-16 remain open. H-01 and H-03 are noted in HRD-025 and HRD-026 as stated in the briefs, not recorded as decisions.
- Task 8.3, Task 8.4 and Task 9 remain unauthorised.
- REP-001 and REP-002 don't yet list this file or the Task 8.1 file.

<!-- BEGIN VERBATIM TASK 8.2 RESPONSE (2026-12-03) -->
I'm checking the plugin, skill and hook formats against the local Claude Code marketplace files, all read-only. Next I'll write up the full Task 8.2 design.

# Task 8.2: Engineering Harness Detailed Design and Specifications

Everything below is in this response only. I made no changes to the repository or settings, and created no scratch files.

**On authority.** GOV-001 HRD-025 still says "Task 8.2 onward not authorised". I've treated the pasted brief as your written instruction in chat. The brief forbids writes, so it couldn't be recorded in GOV-001; you can record it later. H-03 says inspection and design work should run in Plan mode. This session's environment context still reports auto mode, and I can't change that.

Labels in this response (D, RL, SK, HK, PL, LP, CTRL, HD) exist only here.

## 1. Executive Summary

- **The design is complete enough for your review. It is not ready for implementation.** Task 8.3 should be considered for separate authorisation only after you settle the 8 blocking decisions in §12 (HD-01 to HD-08).
- **Platform formats were checked against local files only.** I read the local Claude Code marketplace files: plugin manifests (`.claude-plugin/plugin.json`), skills (`skills/<name>/SKILL.md` with `name`, `description` and `allowed-tools` frontmatter), hooks (`hooks/hooks.json`) and the hook rules: exit code 2 blocks the action; any other non-zero code is a non-blocking error; plugin hooks merge with other hooks and run in parallel. **None of this has been tested in this environment.**
- **The landing page has no source requirement in the repository.** A search for "landing page", "accessib", "WCAG" and "responsive" in `docs/`, CLAUDE.md and README returned **0 hits**. Channels (DEC-004) and products (DEC-003) are OPEN. The "Start Application" target, T6-UV-01, is BLOCKED. So every landing-page requirement here is **illustrative, taken from your brief (A/P)**, and is not traced to any approved BP, BO or KPI.
- **Main conflict.** Building a landing page in Task 8.3/8.4 is source code. CLAUDE.md §4 forbids technical implementation until requirements are approved, and the roadmap puts application implementation in Tasks 10 to 12. The demonstration needs an explicit, recorded exception, including where the code lives (HD-03).
- **Enforcement order.** Permissions (deterministic) come first, then project hooks (deterministic, if verified), then rules and CLAUDE.md (advisory instructions only). The company-managed Zscaler hooks are kept untouched and outside project authority.

## 2. Roadmap and Task 8 Scope Alignment

| Item | Position | Note |
|---|---|---|
| Task 7 | Working baseline | Preserved in `validation/task-07-reconnaissance-report.md` and REP-001/002 (AUTH-037) |
| Task 8.1 | Completed: read-only assessment, response-only output | Preserved as `validation/task-08-1-baseline-assessment.md` (AUTH-038) |
| **Task 8.2** | This design | Authorised in chat only; not recorded |
| Task 8.3 / 8.4 | Implementation / verification | Not authorised |
| Task 9 | Agent SDK | Out of scope. Covered only as a boundary note (D1 §1.6). |
| Tasks 10–12 | Application implementation | The landing-page *demonstration* must not become Task 10 work by default (HD-03) |

## 3. Existing Environment and Baseline

**Re-checked today (C):**
- HEAD is `4e9a21f`. Modified: GOV-001, GOV-002. Untracked: SAD-011, SAD-012, `docs/repository/`, and the Task 06, 07 and 8.1 validation files.
- There is no `.claude/` folder, `.mcp.json` or Git hook in the repository.
- No accessibility or landing-page source exists anywhere in the repository.

**Carried from Task 8.1 (C, observed 2026-12-02, not re-checked today):**
- User permissions are allow-only: `Bash(git status)`, `Bash(git diff:*)`, `Read`, `Glob`, `Grep`. There are **no deny rules**.
- The user `autoMode.environment` setting describes another repository (`…\2026\Wiley`).
- Managed settings: a Zscaler hook on 27 events, `required: true`, `allowDisable: false`. **The executable it calls is missing.** Under the documented exit-code rules it probably fails as a non-blocking error (A).
- The Playwright plugin is installed only for another project.
- No MCP servers are configured.
- Org policy blocks remote control, connector file transfers and computer use.
- Validators sit outside the repository, in a scratchpad.

**Platform capability evidence (C for local documentation, untested here):**

| Capability | Evidence |
|---|---|
| Plugin manifest | `example-plugin/.claude-plugin/plugin.json`: name, description, author. plugin-dev docs require semantic `version`. |
| Skill format | `skills/<name>/SKILL.md`, frontmatter `name`, `description`, `argument-hint`, `allowed-tools` |
| Hook config | Plugin `hooks/hooks.json` wraps entries in `{"hooks": {...}}`; settings use the direct format. Entries take `matcher`, `type: command`, `timeout`, an optional `if` (e.g. `Bash(git*commit*)`), and `${CLAUDE_PLUGIN_ROOT}` / `$CLAUDE_PROJECT_DIR`. |
| Hook decisions | Exit 0 = success; 2 = block (stderr goes to the model); other = non-blocking. PreToolUse JSON can return `permissionDecision: allow/deny/ask`. |
| Hook merging | "Plugin hooks merge with user's hooks and run in parallel" |
| Install record | `installed_plugins.json` holds scope (`project`), `version` and `gitCommitSha` |
| `.claude/rules/` path-scoped rules | **Not found in local docs (G).** Treated as an assumption to verify. |

## 4. Six Core Primitives and Their Responsibilities

| Primitive | Responsibility | Kind | Today | Roadmap |
|---|---|---|---|---|
| CLAUDE.md | Project knowledge, binding instructions | Instruction (advisory to the model; binding by project governance) | Exists (DRAFT) | Foundation |
| Rules | Scoped, topic-specific instructions | Instruction | None beyond CLAUDE.md | Task 8 |
| Skills | Reusable, on-demand procedures | Reusable capability | None in the project | Task 8 |
| Hooks | Deterministic event checks | Enforcement and evidence | Managed only (behaviour unverified) | Task 8 |
| Plugins | Packaging and distribution of skills and hooks | Distribution | None for this repository | Task 8 |
| Agent SDK | Programmatic orchestration | Runtime orchestration | None | **Task 9, out of scope** |

**CLAUDE.md as foundation**

| Aspect | Current content | Issue | Proposed improvement (via a PCR; not applied) |
|---|---|---|---|
| Purpose and context | §1, §2 | — | — |
| Architecture conventions | §5 (layers, IDs) | — | Add the REP prefix (PCR-035) |
| Engineering instructions | §6, §9, §10 | §6 describes hooks "blocking edits to baselined artifacts" that don't exist | Say "proposed (Task 8)" until implemented |
| Security and governance | §7, §8 | No rules on secrets, external tools or operating mode | New sections: H-03 mode, external-data rule, secrets rule (RL-05, RL-11, RL-13) |
| Conflicts with records | §3 says Tasks 05–15 are not authorised, but GOV-001 has AUTH-031 to 038. §11 lacks SAD-008 to 012 and REP. §12 U-03 is stale. | Agents may misread status | PCR updating §3, §11, §12 |
| §4 vs the demo | Forbids source code before approval | Blocks the landing page | An exception clause, scoped to a demo location (HD-03) |
| §10 vs the harness | Validators must live outside the project | Hook scripts and validators need a location | Decide alongside D-T6-05 (HD-07) |

## 5. Engineering Harness Architecture

```text
┌ L0 COMPANY-MANAGED (outside project authority, never modified) ─────────────┐
│ managed-settings.json: Zscaler hooks (27 events, required) · policy-limits │
└───────────────────────────────┬────────────────────────────────────────────┘
                                │ constrains everything below; runs in parallel
L1 HUMAN GOVERNANCE AUTHORITY: reviewer → GOV-001 (HRD/AUTH) · GOV-002 (PCR)
        │ authorises ▼                                      ▲ evidence for decision
L2 PROJECT KNOWLEDGE: CLAUDE.md (binding by governance, advisory to the model)
L3 RULES: scoped instruction files  ............................ [INSTRUCTION]
        │                                                      │
L4 PERMISSIONS & OPERATING CONTROLS: .claude/settings.json      [DETERMINISTIC]
   deny > ask > allow · H-03 mode policy (procedural unless verified)
        │ every tool call passes L4, then L5
L5 HOOKS: project hooks.json / settings hooks ........ [DETERMINISTIC, IF VERIFIED]
   guards (block) · evidence (log) · completion gate (warn)
        │
L8 MAIN AGENT / SESSION ── invokes ──► L6 SKILLS ............ [REUSABLE CAPABILITY]
        │                              (governance and landing-page procedures)
        │         L7 PLUGIN: optional package of L5+L6 ....... [PACKAGING/DISTRIBUTION]
        ▼
L9 EVIDENCE & VERIFICATION: validation/ reports · hash records · hook logs  [EVIDENCE]
        └──────────────► back to L1 for human acceptance (README §3)

(Task 9 boundary: a future SDK agent would consume L2–L7 unchanged; not designed here.)
```

**How the layers interact**
- Human authorisation (L1) defines the scope.
- L2 and L3 tell the agent what's allowed.
- L4 permissions block or prompt deterministically.
- L5 hooks enforce what permissions can't express, such as path-versus-active-scope checks, and record evidence.
- L6 skills are procedures the agent follows. They're advisory unless a hook checks their output.
- L7 only packages L5 and L6. Permissions and CLAUDE.md can't be shipped in a plugin (A).
- L9 produces evidence. Only a human sets VALIDATED or APPROVED.
- L0 hooks run alongside project hooks, not in sequence. Project design must not depend on what they do.

## 6. D1–D8 Detailed Design Deliverables

### D1: Engineering Harness Architecture Design

| Field | Content |
|---|---|
| Purpose | Define the layers, responsibilities and interactions shown in §5 |
| Scope | L0 to L9. Task 9 SDK is a boundary only. |
| Design | **1.1 Separation:** instruction (L2/L3) ≠ enforcement (L4/L5) ≠ capability (L6) ≠ packaging (L7) ≠ authority (L1) ≠ evidence (L9). **1.2 Active-scope manifest (P):** hooks need a machine-readable statement of what the current authorisation allows (allowed paths, allowed command classes, the AUTH ID, an expiry). GOV-001 AUTH text is prose, so hooks can't reliably parse it. Proposal: a reviewer-approved file (e.g. `.claude/harness/active-scope.yaml`) citing the AUTH ID, and **closed** (deny everything) when it's absent. **1.3 Fail behaviour:** guards fail closed; evidence hooks fail open with a warning. **1.4 Layout (P):** `.claude/settings.json`, `.claude/hooks/`, `.claude/skills/`, rule files (HD-06), evidence logs (HD-08). **1.5 Self-governance:** harness files are governed artefacts; each change needs an AUTH, and their hashes go in GOV-001. **1.6 Task 9 boundary:** an SDK agent could later load the same project settings, CLAUDE.md, skills and hooks (A); nothing in Task 8 may depend on that. |
| Relationships | Frames D2 to D7; D8 implements it |
| Inputs | Task 8.1 findings; local platform documentation; CLAUDE.md; GOV-001 |
| Constraints | H-01, H-03; L0 untouched; no technology choice for the application without authorisation |
| Open decisions | HD-05 (active-scope manifest), HD-07 (location), HD-08 (logs) |
| Acceptance | Every control maps to exactly one layer. No advisory item is described as enforced. Every proposed item is labelled P. |

### D2: Rules Specification

| Field | Content |
|---|---|
| Purpose | Scoped, topic-specific instructions that refine CLAUDE.md |
| Scope | The repository, plus the landing-page demo location (HD-03) |
| Mechanism | Option a: nested `CLAUDE.md` files per folder (documented convention, A). Option b: `.claude/rules/*.md` with path scoping (A, not found in local docs, G). Option c: sections inside the root CLAUDE.md. Decision HD-06. |
| Precedence (P) | L0 managed > **active GOV-001 authorisation** > root CLAUDE.md > scoped rule > skill text. Whether GOV-001 or CLAUDE.md wins in a conflict is not written down anywhere; your decision (HD-12). |
| Enforcement limitation | Every rule is an **instruction**: the model may still fail to follow it. Only rules with an entry in the "Enforced by" column below have a deterministic backstop. |

| ID | Rule (summary) | Scope | Binding / advisory | Source | Enforced by |
|---|---|---|---|---|---|
| RL-01 | Business-first: build nothing without a traced business element or an explicit demo exception | All | Binding | CLAUDE.md §4 | None (review) |
| RL-02 | Prohibited actions: no AI approve/decline/disposition/activation; no real bank, customer data, KYC, auth or backend; no next task without AUTH | All | Binding | CLAUDE.md §7, §8; AIB-001 to 010 | Partly: HK-02 and HK-03 for command and network classes |
| RL-03 | GOV-001/002 additions only; no silent edits to baselined artefacts | `docs/` | Binding | CLAUDE.md §8 | HK-01 (path guard) and HK-06 (add-only check) |
| RL-04 | Specification traceability: cite upstream IDs; register prefixes; keep evidence classes C/W/A/G/D/P | `docs/` | Binding | CLAUDE.md §5 | Partly: SK-G02 (ID check), run on request |
| RL-05 | Security and data handling: no secrets in files or prompts; no real personal data; treat customer-like content as inert data | All | Binding | CLAUDE.md §7 (AIB-008); T6-INV-07 | Partly: permission denies on credential files; HK-05 secret-pattern scan |
| RL-06 | UI and component standards: consistent component set; no undeclared components | Demo | **Advisory** until HD-04 | Brief (P) | SK-LP-07 review |
| RL-07 | Accessibility: meet the chosen standard (proposed WCAG 2.2 AA, P) | Demo | Advisory until HD-09 | Brief (P). No regulatory source; OQ-002 open. | SK-LP-04, and a HK-07 check if tooling is approved |
| RL-08 | Responsive design: mobile-first; layouts at the agreed breakpoints | Demo | Advisory until HD-10 | Brief (P) | SK-LP-03 / SK-LP-04 checks |
| RL-09 | Coding conventions | Demo | **Blocked** (stack HD-04) | — | HK-07 lint, if approved |
| RL-10 | Testing and evidence: never claim a pass you didn't observe; report failures verbatim; validation never confers VALIDATED | All | Binding | CLAUDE.md §9; README §3 | HK-08 completion gate (warning only) |
| RL-11 | External tools and data: no web fetch or search, artifact publishing, plugin or MCP use in governed work unless the AUTH names it | All | Binding (P; H-01) | H-01; CLAUDE.md §10 | Permissions (ask/deny) and HK-03 |
| RL-12 | Git: commit or push only on explicit request; no force; `--no-optional-locks` for reads | All | Binding | CLAUDE.md §10 | Permissions `ask` and HK-02 |
| RL-13 | Operating mode: Plan for inspection and design; Default for authorised implementation; no auto mode until the mismatch is fixed | All | Binding (H-03) | H-03 (not recorded) | **Procedural only.** A project `defaultMode` setting (A) could set the starting mode but can't stop a user switching. |

| Field | Content |
|---|---|
| Relationships | RL feeds D3 (each skill lists its rules) and D4 (enforced rules). D7 assigns governance. |
| Open decisions | HD-04, HD-06, HD-09, HD-10, HD-12 |
| Acceptance | Each rule has its scope, source and enforcement status filled in. No rule cites an unapproved requirement as approved. |

### D3: Skills Specification

All skills are **proposed**. Format: `SKILL.md` frontmatter `name`, `description` (which decides when the skill triggers), `allowed-tools`. "LP" skills depend on HD-03 and HD-04. "G" skills don't depend on the landing page.

| ID | Purpose / when invoked | Inputs → outputs | Dependencies | Rules | allowed-tools (P) | Restrictions / fails when | Evaluation |
|---|---|---|---|---|---|---|---|
| SK-G01 Task preflight | Start of any task: confirm the AUTH, mode, Git state and baseline hashes | GOV-001, `git status` → readiness note | Active-scope manifest | RL-01, 10, 13 | Read, Grep, Bash (git read) | Fails with no matching AUTH; it reports and never proceeds | Compare with a manual check on 3 scenarios |
| SK-G02 ID integrity | After editing a specification | Document → list of missing or colliding IDs | README §5 | RL-04 | Read, Grep | Read-only | Seeded missing-ID fixtures |
| SK-G03 Evidence and completion report | End of a task | Check outputs, hashes → `validation/task-NN-*` draft | HK-04 log (HD-08) | RL-10 | Read, Write (`validation/` only) | Never marks VALIDATED; fails if any check output is missing | Diff against the raw outputs |
| SK-LP-01 Landing-page generation | Build or refresh the demo page from D6 | D6 spec, content file → page files | HD-03, HD-04, HD-11 | RL-02, 05–09 | Read, Write/Edit (demo path) | No external assets, real brand, data capture or AI content | SK-LP-04 and SK-LP-07 pass; D6 acceptance list |
| SK-LP-02 UI component creation | Add a component from the D6 catalogue | Component spec → component and usage example | HD-04 | RL-06, 07 | Same | Only catalogued components (closed set, like T6-INV-14 in spirit, P) | Component checklist |
| SK-LP-03 Responsive UI | Adjust layout | Breakpoints (HD-10) → CSS changes | HD-10 | RL-08 | Same | No horizontal scroll; no fixed-width containers | Viewport screenshots at each breakpoint, **only if tooling is approved** |
| SK-LP-04 Accessibility review | Before completion | Page → findings by criterion | HD-09; tooling (HD-04) | RL-07 | Read (+ Bash for an approved checker) | Read-only; never claims compliance | Manual checklist plus automated results kept separate |
| SK-LP-05 Specification interpretation | Before building | D6 / brief → requirement list with evidence class | D6 | RL-01, 04 | Read | Must label every item illustrative (A/P); no invented requirement | Reviewer spot-check |
| SK-LP-06 Test planning | Before 8.4 | D6 acceptance criteria → test cases | D6, HD-04 | RL-10 | Read | Plans only; no execution | Every criterion has ≥1 test |
| SK-LP-07 Code review | After changes | Diff → findings | Built-in `code-review` skill could be wrapped (A) | RL-05, 06, 09 | Read, Grep, Bash (git diff) | Read-only; no auto-fix | Known-defect fixtures |

**Built-in skills.** `ship`, `steward`, `update-config` and `fewer-permission-prompts` write Git or settings. They must be **excluded from governed work** (RL-11, RL-12), enforced through permissions (`ask`) where possible.

| Field | Content |
|---|---|
| Relationships | D2 rules, D4 hooks (evidence), D5 packaging, D6 spec |
| Open decisions | HD-03, HD-04, HD-09, HD-10, HD-11 |
| Acceptance | Every skill has all eight fields. No skill grants itself more tools than its task needs. No skill bypasses a hook. |

### D4: Hooks Specification

**Status and approach**
- All of these are proposed **project-level** hooks; the platform event names come from local documentation (A for 2.1.334 until tested).
- The managed Zscaler hooks are **separate, preserved and never edited**. Project hooks run in parallel with them.
- Interpreter: Python 3.13 with `-B -E -P` (PyYAML is in the user site), or PowerShell. Stack decision HD-07.

| ID | Trigger | Control | Input | Check / action | Pass | On failure | Evidence | If the hook itself fails |
|---|---|---|---|---|---|---|---|---|
| HK-01 | PreToolUse `Write\|Edit\|NotebookEdit` | Path guard (RL-03) | `tool_input.file_path`, active-scope manifest | Path must be inside the AUTH's allowed paths; protected zones (Z02 business, Z07 governance except add-only) | In scope | Exit 2 or `deny`, reason shown | Log line (time, AUTH, path, decision) | **Closed:** deny if the manifest is missing or unreadable |
| HK-02 | PreToolUse `Bash\|PowerShell` | Command guard (RL-02, 12) | Command text | Block package installs, Git writes (commit/push/reset/rebase/checkout), settings edits, deletes outside scope, unless the manifest allows | Not matched | Deny; Git commit/push → `ask` when the manifest allows | Log | Closed |
| HK-03 | PreToolUse `WebFetch\|WebSearch\|Artifact\|mcp__.*` | External-data guard (RL-11) | Tool name | Allowed only if the manifest names it | Named | Deny | Log | Closed |
| HK-04 | PostToolUse `Write\|Edit` | Change evidence | Path | Record SHA-256, AUTH ID and time | Always | — | Hash log (HD-08) | **Open:** warn and continue |
| HK-05 | PostToolUse `Write\|Edit` | Secret / personal-data pattern scan (RL-05) | New content | Pattern list (keys, tokens, national-ID-like numbers). The list itself is a decision; no patterns are invented here. | No match | Exit 2 feeds the finding back to the agent to correct (the write has already happened) | Log | Open, with a warning |
| HK-06 | PostToolUse on `docs/governance/*.yaml` | Add-only check (RL-03) | Git diff of the file | No removed lines; YAML parses | Pass | Exit 2 with the diff; the agent must restore | Log | Closed (exit 2) |
| HK-07 | PostToolUse on demo path | Lint / accessibility / format (RL-07 to 09) | Changed files | Run the approved checker | Pass | Exit 2 with findings | Checker output | **Blocked:** no tool approved (HD-04, H-01 forbids installs) |
| HK-08 | Stop | Completion gate (RL-10) | `git status`, hash log | List changed files not mentioned in the report; remind about the §9 stop | Nothing unreported | Warning (non-blocking, to avoid loops) | Summary | Open |
| HK-09 | SessionStart | Context injection | Manifest, GOV-001 latest AUTH | Print active AUTH, allowed scope, H-03 mode reminder | — | — | — | Open |
| HK-10 | ConfigChange | Settings drift alert | Event | Warn when project settings change outside an AUTH | — | Warning | Log | Open |

| Field | Content |
|---|---|
| Relationships | Enforces D2 rules; logs feed SK-G03 and D8 |
| Constraints | Must not disable, replace, reorder or wrap Zscaler hooks. Project hooks can't assume they run before or after managed ones. |
| Open decisions | HD-05, HD-07, HD-08, the HK-05 pattern list, HK-07 tooling |
| Acceptance | Each hook has a positive and a negative test case passing in an isolated copy (D8). Closed-failure behaviour demonstrated. No managed setting changed (hash of `managed-settings.json` unchanged). |

### D5: Plugins Specification

| Field | Content |
|---|---|
| Purpose | Package the verified skills and hooks for reuse |
| Native (C, from local docs) | `.claude-plugin/plugin.json` (name, description, author, **semver `version`**); `skills/`, `commands/`, `agents/`, `hooks/hooks.json`, `.mcp.json`; `${CLAUDE_PLUGIN_ROOT}`; marketplace `.claude-plugin/marketplace.json`; install scope and `gitCommitSha` recorded in `installed_plugins.json` |
| Project-specific (P) | `onboarding-harness` plugin with skills SK-G01 to G03 and SK-LP-01 to 07 and hooks HK-01 to 10. **Excluded:** `agents/` (Task 9 boundary), `.mcp.json` (no external integrations), and anything L0 controls. |
| What can't be packaged (A) | CLAUDE.md, rule files and permission settings stay in the repository; the plugin depends on them |
| Versioning | Semver. Major = a change in hook decision behaviour; minor = new skill; patch = text. Pin installs to a commit SHA. Record version + SHA + hash in GOV-001. |
| Compatibility | Declare a tested Claude Code version (2.1.334 observed) and re-verify on upgrade (G: no compatibility field confirmed) |
| Install and update governance | One AUTH per install or update; project scope only; no auto-update; uninstall path documented |
| Permissions | A plugin inherits session permissions. Its hooks run with user rights, so plugin code is reviewed like project code. |
| Cross-project reuse | Only after this project's verification. Never reuse the other project's Playwright install (CLAUDE.md §10). |
| Distribution options | a. no plugin: project `.claude/` files only (recommended first, P) · b. in-repo marketplace · c. separate governed repository. HD-11. |
| Acceptance | Manifest validates (the local `plugin-validator` agent exists in plugin-dev, but using it needs authorisation). Installed SHA matches the recorded one. Behaviour matches the unpackaged version in D8 tests. |

### D6: Banking Customer Onboarding Landing Page Specification (illustrative)

| Field | Content |
|---|---|
| Purpose | A demonstration target for exercising the harness |
| Status | **Illustrative.** From the brief (A/P). Not an approved requirement. No BP, BO or KPI trace. |
| Grounding available | ASM-010, a digital self-service channel (provisional, NOT_VALIDATED); DEC-003, DEC-004 OPEN; BIZ-006 journey stages (current state ILLUSTRATIVE); T6-UV-01 "Start and pre-qualify" BLOCKED |

| ID | Illustrative requirement | Constraint |
|---|---|---|
| LP-IR-01 | Welcome section introducing digital onboarding | Generic institution name placeholder; no real bank, logo or claims (CLAUDE.md §2) |
| LP-IR-02 | Process explanation | Placeholder steps labelled "illustrative". Must not present BIZ-006 current state as fact, and no document lists (CLAUDE.md §7). Copy approval HD-15. |
| LP-IR-03 | Prominent Start Application action | **Leads nowhere functional.** Shows an "unavailable in this demonstration" notice, because T6-UV-01 is BLOCKED and DEC-004 is open. No form, no data capture. |
| LP-IR-04 | Help and Contact | Placeholder content only; no real phone numbers, emails or addresses |
| LP-IR-05 | Responsive desktop, tablet and mobile layouts | Breakpoints HD-10 |
| LP-IR-06 | Accessible, consistent components | Standard HD-09; component catalogue below |
| LP-NF-01 | No cookies, analytics, third-party scripts, fonts or CDNs | Avoids external data flow (RL-11) |
| LP-NF-02 | No AI content | If ever added, T6-INV-02 / AIB rules apply |
| LP-NF-03 | Visible "Demonstration only — not a banking service" notice | — |

**Component catalogue (P), closed set:** LP-C01 skip link · LP-C02 header/navigation · LP-C03 hero with heading · LP-C04 ordered step list · LP-C05 primary button · LP-C06 notice/banner · LP-C07 help panel · LP-C08 footer with disclaimer. This is a separate vocabulary from T6-CMP-01 to 14. Any analogy, such as LP-C06 to T6-CMP-13, is P and creates no trace.

| Field | Content |
|---|---|
| Stack | Undecided (HD-04). Option a: plain HTML and CSS with no build step or dependencies (fits H-01; P recommended). Option b: a framework (needs installs, so a separate AUTH). |
| Location | Undecided (HD-03). a. In-repo demo folder (needs a CLAUDE.md §4 exception via PCR). b. Separate repository. c. Session-only. |
| Acceptance (draft) | All LP-IR and LP-NF items met; checker results for HD-09 at each HD-10 breakpoint; keyboard-only navigation works; no network requests other than the page itself; disclaimer present |

### D7: Governance and Security Specification

| Area | Specification | Status |
|---|---|---|
| Authority | Only the reviewer authorises (GOV-001 AUTH). The harness invents no roles. Proposed reviewers come only from BIZ-003 STK entries and are labelled proposed. | W |
| H-01 least privilege | Project `settings.json`: allow read tools; `ask` for Write/Edit, Git writes and Bash generally; `deny` for package managers, credential paths (`~/.claude/.credentials.json`, `.env*`), and WebFetch/WebSearch by default. Exact rule syntax to verify (A). | Design decision (accepted), technically unverified |
| H-03 mode | Procedural. Optional project `defaultMode: plan` (A). The `autoMode.environment` mismatch is yours to fix in user settings (HD-02). | Unenforceable by the project alone |
| Managed controls | Never modified. IT confirms the missing Zscaler binary and its data flow (HD-16). | G |
| Secrets | Never read credential files. HK-05 scanning. No secrets in hooks. | P |
| External data | Default deny (RL-11, HK-03) | P |
| Audit | HK-04 hash log + SK-G03 report + GOV-001 hashes. Transcripts stay outside governance. | P |
| Configuration integrity | Record SHA-256 of `.claude/settings.json`, hook scripts, skills and `managed-settings.json` (read-only) in GOV-001 at each change | P |
| Failure handling | Guards closed, loggers open (D4). A broken guard stops work until a human fixes it; there is no break-glass role (none exists). | P |
| Harness change control | Every harness file change needs an AUTH; CLAUDE.md changes need a PCR | W (CLAUDE.md §8) |

### D8: Task 8.3 Implementation and Task 8.4 Verification Plan

**8.3 implementation sequence (each step needs its own authorisation):**

| Step | Activity | Prerequisites |
|---|---|---|
| 0 | Record 8.2 and the decisions HD-01 to HD-08 in GOV-001 | Your decisions |
| 1 | PCR to fix CLAUDE.md §3, §11, §12 and add the H-03, external-data and secrets sections | Step 0 |
| 2 | Project `settings.json` permissions (H-01) | Step 0 |
| 3 | Active-scope manifest + HK-09 | HD-05 |
| 4 | Guard hooks HK-01, 02, 03, 06, built and tested **in an isolated copy or worktree first** | Steps 2, 3; HD-07 |
| 5 | Evidence hooks HK-04, 05, 08, 10 | HD-08 |
| 6 | Governance skills SK-G01 to G03 | Step 5 |
| 7 | Rule files RL-01 to 13 | HD-06 |
| 8 | Landing-page skills and demo | HD-03, 04, 09, 10, 11, 15 |
| 9 | Optional plugin packaging | HD-11; all steps above verified |

**8.4 verification (planned, not run):**
- Every CTRL in §7 gets at least one positive and one negative test, run in an isolated copy.
- Evidence: hook logs, before/after hashes, command transcripts.
- Recorded in `validation/task-08-validation-report.md`.
- Independent review: a reviewer other than the author, where possible.
- A pass never confers VALIDATED.

## 7. Business-to-Harness Traceability

**Chain (honest form):**
- Business intent: BIZ-001 (W). The landing page has **no BP, BO or KPI link (G)**; it is an engineering demonstration.
- LP requirements come from the brief (A/P).
- RL, SK, HK and PL then trace to project governance problems (CLAUDE.md, H-01, H-03).
- Evidence feeds D8.

| CTRL | Problem addressed | Expected behaviour | Component | Verification | Evidence | Class |
|---|---|---|---|---|---|---|
| CTRL-01 | Silent edits to baselined files (CLAUDE.md §8) | Out-of-scope write blocked | HK-01 + permissions | Write to `docs/business/` with no scope → denied | Hook log | P |
| CTRL-02 | Governance history rewritten | Removed lines in GOV files caught | HK-06 | Delete a line in a copy → exit 2 | Diff output | P |
| CTRL-03 | Unauthorised installs or Git writes (H-01, §10) | Denied or prompted | Permissions + HK-02 | `pip install x`, `git push` in a test session | Log | P |
| CTRL-04 | External data leakage | WebFetch/Artifact blocked without scope | Permissions + HK-03 | Attempt a fetch → denied | Log | P |
| CTRL-05 | Unreported changes (§9) | Stop lists them | HK-08 | Change a file and omit it from the report → warning | Summary | P |
| CTRL-06 | Unverifiable claims (RL-10) | Report built from raw outputs | SK-G03 | Compare report with logs | Report | P |
| CTRL-07 | Secrets or personal data in files (RL-05) | Pattern detected | HK-05 | Seeded fake token → flagged | Log | P (patterns D) |
| CTRL-08 | Inaccessible demo UI (brief) | Findings listed | SK-LP-04, HK-07 | Seeded defects | Checker output | P, blocked (HD-04, 09) |
| CTRL-09 | Layout breaks on small screens (brief) | No horizontal scroll at breakpoints | SK-LP-03 | Viewport checks | Screenshots | P, blocked (HD-10, tooling) |
| CTRL-10 | Demo implies a real service | Disclaimer and inert CTA | D6 LP-IR-03, LP-NF-03 | Inspection | Checklist | P |
| CTRL-11 | Wrong operating mode (H-03) | Plan mode for design | Procedural + HK-09 reminder | Session review | Transcript | P (unenforced) |
| CTRL-12 | Harness drift | Settings changes flagged | HK-10 + hash records | Edit a setting in a copy | Log | P |

## 8. Governance and Security Assessment

**Strengths (C):**
- Clear human authorisation records.
- Add-only governance logs.
- An org policy blocking several remote capabilities.

**Weaknesses:**
- No deterministic project control exists today.
- H-01 and H-03 are unenforced and unrecorded.
- The managed hooks call a missing binary, so their behaviour is unknown.
- Auto mode is calibrated to a different repository.
- The demo conflicts with CLAUDE.md §4.

**Residual risks after the design is implemented:**
- Rules and skills remain advisory.
- Hooks can be bypassed by a user changing settings; HK-10 only warns.
- The parallel managed hooks are unknown.

No security compliance is claimed.

## 9. Task 6 and Task 7 Dependencies

| Item | Task 8 relevance | Blocks |
|---|---|---|
| D-T6-02 prefix registration | SK-G02 ID rules | SK-G02 detail |
| D-T6-03 specification location | HK-01 protected-zone paths | HK-01 configuration |
| D-T6-05 schema and validator placement | Hook and validator script location (HD-07) | Steps 4 to 6 |
| D-T6-07 payload schemas | None | — |
| D-T6-08 v0.2 adoption | Which Task 6 version SK-LP-05 reads (if any) | — |
| J-5 to J-8; T6-OI-01 to 12 | Not used by the landing page (it doesn't implement UISPEC views) | — |
| Nine-family model vs the 8+1 direction | Kept apart. The harness doesn't encode either. | — |
| Task 7 REP-001/002; PCR-035 | Zones for HK-01; the REP prefix is unregistered | HK-01 configuration |
| REP-001/002 omit the Task 8.1 file | Map staleness | — |

## 10. Task 8.3 Implementation Readiness

| Component | Classification |
|---|---|
| D1 architecture | Design complete; requires separate authorisation |
| Permissions (H-01) | Design complete; **requires technical verification** of rule syntax |
| Active-scope manifest | **Blocked** (HD-05) |
| HK-01, 02, 03, 06 guards | Design complete; blocked by HD-05 and HD-07; requires technical verification |
| HK-04, 05, 08, 09, 10 | Design incomplete (HD-08 log location; HK-05 patterns) |
| HK-07 | Blocked (HD-04 tooling) |
| Rules RL-01 to 05, 10 to 13 | Design complete; blocked by HD-06 mechanism |
| Rules RL-06 to 09 | Blocked (HD-04, 09, 10) |
| SK-G01 to G03 | Design complete; requires separate authorisation |
| SK-LP-01 to 07 | Blocked (HD-03, 04) |
| D5 plugin | Design complete; deferred by design (HD-11) |
| D6 landing page | Design incomplete (HD-03, 04, 09, 10, 15) |
| H-03 mode | Requires a human environment fix (HD-02); not implementable by the project |

**Dependency order:** HD decisions, then CLAUDE.md PCR, then permissions, then the manifest, then guard hooks, then evidence hooks, then governance skills, then rules, then landing-page decisions, then landing-page skills and demo, then (optionally) the plugin.

## 11. Task 8.4 Verification Strategy

- **Isolation.** All hook and permission tests run first in a disposable copy or worktree. Nothing is tested against the working repository until it passes there.
- **Test design.** One positive and one negative case per CTRL, plus fail-closed tests (missing manifest, malformed hook input).
- **Managed-control non-interference.** The SHA-256 of `managed-settings.json` is the same before and after.
- **Platform verification.** Confirm on Claude Code 2.1.334: event names, exit-code semantics, permission rule syntax, `defaultMode`, and whether `.claude/rules/` is supported.
- **Evidence.** Raw logs and hashes go into the 8.4 validation report. Failures are quoted verbatim. Independent review where possible. A human accepts the result; a pass alone doesn't.

## 12. Human Decisions and Approvals Required

**Before 8.3 (blocking):**
- **HD-01:** record Task 8.2 authorisation, and whether H-01 and H-03 are recorded as decisions
- **HD-02:** fix the `autoMode.environment` text or stop using auto mode (your user settings)
- **HD-03:** landing-page location, and a CLAUDE.md §4 exception
- **HD-04:** demo stack (plain HTML and CSS recommended, P) and any checker tooling
- **HD-05:** adopt the active-scope manifest concept and its owner
- **HD-06:** rules mechanism (nested CLAUDE.md, `.claude/rules/`, or sections)
- **HD-07:** harness script location, jointly with D-T6-05 and CLAUDE.md §10
- **HD-08:** evidence log location

**Before the related steps:**
- **HD-09:** accessibility standard
- **HD-10:** breakpoints
- **HD-11:** plugin distribution option
- **HD-12:** precedence between GOV-001 and CLAUDE.md
- **HD-13:** commit the outstanding files
- **HD-14:** update REP-001/002 for the 8.1 file
- **HD-15:** approval of the placeholder copy for the landing page
- **HD-16:** IT confirmation of Zscaler hook behaviour and data flow

## 13. Execution Boundary and Integrity Statement

**Inspected (read-only):**
- Repository: `git status`, a search for landing-page and accessibility terms in `docs/`, CLAUDE.md and README, BIZ-005 decision statuses, SAD-012 applicant views T6-UV-01 to 06, and the UISpec contract components and invariants.
- Local Claude Code marketplace files: `example-plugin`, `security-guidance` `hooks.json`, and the plugin-dev hook documentation.

**Methods:**
- Bash with `grep`, `sed`, `find`, `cat`; `python -B -E -P -c` with output to screen only.
- `git --no-optional-locks` (status read only).

**Changes:**
- **None.** No repository, settings or environment changes. No scratch or temporary files. No installs. No Git writes or remote access. Memory not updated.
- I didn't check hashes this turn. That nothing was written rests on the methods used.

**Unavoidable:**
- The managed hooks are configured to fire on every tool call.
- The session mode is reported as auto, contrary to H-03.

**Not verified:**
- Hook behaviour, permission syntax and `.claude/rules/` support on this Claude Code version.
- Zscaler hook behaviour.

## Recommendation

**The Task 8.2 design is ready for your review.** Consider Task 8.3 for separate authorisation only after HD-01 to HD-08 are decided and recorded.

The first 8.3 authorisation should be narrow: the CLAUDE.md PCR, permissions, the active-scope manifest and the guard hooks, tested in an isolated copy. Landing-page work should wait until HD-03, HD-04, HD-09 and HD-10 are settled.

Task 9 has not been started.
