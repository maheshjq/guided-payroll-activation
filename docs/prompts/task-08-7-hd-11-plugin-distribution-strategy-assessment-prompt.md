# HD-11: Plugin Distribution Strategy Assessment

## Objective

Assess whether the Repository Assurance Assistant (RAA), under the currently approved Task 8 design, requires a Claude Code Plugin or should remain implemented as project-level Rules and text-only Skills, for the guided-payroll-activation repository.

Make a recommendation based on the actual repository, installed Claude Code version and locally available documentation.

Business context. Guided Payroll Activation remains the project. It is a documents-and-diagrams repository for improving bulk guided activation of employee profiles in a payroll management system, with three target metrics: 65 percent faster activation, 75 percent fewer support touchpoints per 1,000 activations and a 99.8 percent first-time-right rate. The RAA is engineering-time tooling that helps a person inspect this repository's governance, specifications, traceability and gaps (RAA-D1, HRD-010). It is not part of the payroll product. A Plugin is justified only if it solves a real current need of the people working on these documents. The payroll product, its proposed Google Cloud stack (DEC-022) and the business decisions in BIZ-005 are not part of this assessment.

HD-11 is the learning guide's label for this question. No HD-11 record exists in this repository. A recommendation is not an approved decision.

## 1. Establish the approved baseline

First confirm the session mode and stop if it is Auto mode (HRD-003). Run a read-only Git status and record any files already modified or untracked. Confirm that GOV-001 holds HRD-002, HRD-003, HRD-010 to HRD-014 and AUTH-002 to AUTH-005. If any is missing, stop and report.

Inspect and use:

- `CLAUDE.md`
- `docs/governance/GOV-001-decision-and-baseline-log.yaml`
- GOV-002. The learning guide cites it. There is no GOV-002 in this repository. Confirm that, and treat GOV-001 as the only governance record. PCRs live in the documents that define them, for example `validation/task-01-completion-record.md` and ARC-007.
- The Task 08.1 assessment, `docs/harness/task-08-1-engineering-harness-baseline-assessment.md`, and the HD-01 reconciliation recorded in GOV-001 (HRD-002 to HRD-009, AUTH-001). The guide's Task 8.1 and Task 8.2 validation reports do not exist as separate files.
- HRD-002, HRD-003 and HRD-010 to HRD-014 and their corresponding AUTH records (AUTH-002 to AUTH-005). These stand in for the guide's HRD-027 through HRD-034. Include HRD-012 (HD-05, manifest deferred), HRD-013 (HD-06, root CLAUDE.md only) and HRD-014 (HD-07, no Hooks or supporting scripts for the current scope).
- Relevant Task 6 unresolved decisions: `docs/specifications/SPEC-001-structured-specifications-and-uispec-contract.md` section 10.9 and the preserved Task 06 and BIZ-005 decisions (E81-DR-12). These concern the payroll product. State whether any affects packaging, or that none does.
- The approved RAA design decisions RAA-D1 through RAA-D6 (HRD-010, with HRD-011 and AUTH-002).
- Also `docs/repository/REPO-001-repository-architecture-and-maps.md` (sections 9 to 14 and review question 3 and question 5) and `README.md`.

Confirm the following:

- The RAA is an engineering-time Harness capability operating within the main Claude Code session (RAA-D1).
- The RAA uses reviewed Rules and text-only `SKILL.md` procedures (RAA-D1, RAA-D3, HRD-013).
- No standalone application or autonomous agent is approved (RAA-D1).
- No validator or check scripts, Hooks or dependency installations are approved (RAA-D3, HRD-014).
- RAA reports remain session-only (RAA-D5).
- GOV-001 remains the governance authority (HRD-012). There is no GOV-002.
- No Plugin has yet been approved for the RAA, and no project-level Plugin configuration or `.claude/` directory exists. Report what you find. Do not assume it.
- Task 08.3 implementation, meaning building the RAA or any RAA capability, remains unauthorised (HRD-010 exclusions, AUTH-005). In this repository Task 08.3 was also the governance-recording prompt and Task 08.4 was the HD-05 assessment. Both are complete.

Do not assume any proposed Skill or Plugin already exists.

## 2. Inspect the actual environment

Read-only inspect:

- Installed Claude Code version, and where you ran. HRD-013 notes that the CLI on PATH was 2.1.332 and the VS Code extension bundled 2.1.335. HRD-014 notes the cloud environment was not re-verified. Record any difference.
- Available local Plugin documentation.
- Plugin manifest and directory conventions.
- How Plugin Skills, Hooks, Rules and other components are packaged.
- Whether Plugins can be project-local or user-level.
- How Plugins are enabled, disabled, updated and distributed.
- Whether Plugin installation introduces additional permissions, execution paths or dependencies.
- Existing repository structure and any current Plugin configuration.
- The Plugins already present at user and managed level, by name and enabled state only. The Task 08.1 assessment found three synced catalogue Plugins (design, engineering and productivity) with an empty `enabledPlugins` map, whose connectors fail with a proxy 403 or need authentication (E81-F-10, E81-F-18, E81-F-19). Re-check, and do not print connector URLs, MCP configuration, environment variables, tokens or script contents. Name a file by its path only.

Distinguish documented capabilities from features that are merely assumed or not verified in this environment.

## 3. Compare the following options

Option A, No Plugin

Keep the RAA as project-level root `CLAUDE.md` Rules and text-only Skills. This is consistent with HRD-013.

Option B, Project-local Plugin

Package the RAA capabilities as a Plugin within the project repository.

Option C, External or shared Plugin

Package the RAA as a reusable Plugin that could be distributed across projects or teams.

Option D, Hybrid

Keep project-specific governance in `CLAUDE.md` and GOV-001, while distributing reusable RAA procedures through a Plugin.

For each option, assess:

- Fit with the approved RAA design (RAA-D1 to RAA-D6).
- Governance and authorization implications, including whether it needs a new GOV-001 record or a change to `CLAUDE.md` (RAA-D2).
- Security and least-privilege implications (HRD-002), including the connector and MCP exposure found in E81-F-18 and E81-F-19.
- Portability and reusability, and whether a second project or team exists that needs the same procedures.
- Maintainability and version control.
- Installation and dependency requirements.
- Risk of creating a second source of governance authority beside GOV-001 (HRD-012).
- Whether it introduces unnecessary complexity at the current stage.
- Compliance with the `CLAUDE.md` rule that this is a documents-and-diagrams repository with no application code, and its interaction with the open REPO-001 question 3 and E81-DR-06 on whether code may enter the repository.

## 4. Assess the future architecture

Consider the finalized hybrid Harness architecture and the programme boundaries:

- Task 8: Rules, Skills, Hooks and Plugins, as now scoped by HRD-010 and HRD-012 to HRD-014.
- Task 9: Agent SDK and agentic engineering loop (excluded by HRD-010).
- Task 13: Evaluation Harness.
- Task 14: Feedback and continuous improvement.
- Task 15: Production hardening, deployment and observability.

Only Task 09 appears in GOV-001. Tasks 13 to 15 appear in the learning guide and in no repository document. Treat them as roadmap references from the guide (A) and say so.

Explain whether Plugin packaging is necessary now or whether it should be deferred until reuse, distribution or integration requirements become clearer. Consider the open Hook decisions, because a Plugin can carry Hooks (HRD-014, E81-DR-05, E81-DR-07).

Do not treat a future architectural possibility as an existing implementation.

## 5. Make a recommendation

Recommend one option and explain:

1. Why it best fits the approved RAA design.
2. What capabilities are actually needed now.
3. What additional capabilities a Plugin would introduce.
4. What risks or costs it would create.
5. What evidence would justify reconsidering the decision later.

Identify any unresolved decisions or dependencies, including:

- Whether HD-11 can be decided independently of REPO-001 question 3, E81-DR-06 and HD-07a.
- How the synced catalogue Plugins and the managed zscaler-ai-protect hooks interact with any option.
- Whether REPO-001 question 5 (no authorization register) affects who approves a Plugin.
- Whether Plugin behaviour differs between the CLI and the VS Code extension versions.

## 6. Required output

Produce a concise HD-11 assessment report containing:

- Assessment scope and environment.
- Confirmed evidence.
- Options comparison.
- Recommended option and rationale.
- Risks and limitations.
- Proposed HD-11 decision wording.
- Decisions requiring explicit human approval.
- Dependencies and recommended next step.

Classify conclusions appropriately as Confirmed (C), Working Baseline (W), Assumption (A), Information Gap (G), or Decision Required (D). Use P for a proposed interpretation, as the Task 08.1 assessment does.

## 7. Strict execution boundaries

This is a read-only assessment, in Plan mode (HRD-003). Return the report in the session only. No report is written to the repository (RAA-D5).

Do NOT:

- Create, edit or delete repository files, and do not create scratch or temporary files.
- Create a Plugin manifest or Plugin directory.
- Create or edit Skills, Rules or Hooks, or create any `.claude/` directory.
- Install, enable, disable, update, sync or run a Plugin. Do not run any `claude plugin` subcommand, including list. Running `claude --version` is permitted.
- Change Claude Code settings, permissions or operating mode.
- Install dependencies or execute implementation scripts, including through npx, and do not run any Hook or MCP server.
- Modify GOV-001 or `CLAUDE.md`, or change `README.md` or REPO-001. There is no GOV-002.
- Create HRD, AUTH or PCR records.
- Perform Git staging, commits or other Git write operations, including remote operations.
- Fetch documentation from the network. If behaviour cannot be verified from local sources, record it as an information gap.
- Begin Task 08.3 implementation, or Task 09 onward.

Do not claim that a Plugin exists or is supported by the installed version unless verified from available evidence.

**Task 08.3 implementation remains unauthorised. No implementation authorization is granted by this assessment.**

Stop if the inspection cannot be done within these boundaries. The reviewer decides HD-11, and any record of that decision is a separate, authorised GOV-001 update.
