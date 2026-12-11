# HD-11: Plugin Distribution Strategy Assessment

## Human authorisation

I authorise a read-only assessment, for the guided-payroll-activation repository, of whether the Repository Assurance Assistant (RAA) needs a Claude Code Plugin or should stay as project-level Rules and text-only Skills, subject to these restrictions:

1. Read-only inspection of the repository, the installed Claude Code version and its locally available documentation, in Plan mode. Do not use Auto mode (HRD-003).
2. Reading Plugin metadata is permitted: Plugin names, versions, manifest keys, component types (Skills, Hooks, MCP servers, commands, agents) and whether each Plugin is enabled. Do not print environment variables, tokens, credentials, connector URLs or the contents of scripts or MCP configuration. Name a file by its path only.
3. Response-only reporting in the Claude Code session. No report is written to the repository (RAA-D5).
4. No file creation, modification, deletion, movement or renaming, and no scratch or temporary files.
5. No .claude/ directory, Plugin, Plugin manifest, Skill, Rule, Hook, script or validator file is created.
6. No change to CLAUDE.md, GOV-001, README.md, REPO-001, settings, permissions or operating mode.
7. No Plugin is installed, enabled, disabled, updated, synced or executed. Do not run any `claude plugin` subcommand, including list, and do not run any Hook, implementation script or MCP server. Running `claude --version` to read the version is permitted.
8. No dependency or package installation, including through npx.
9. No network fetch of documentation. If behaviour cannot be verified from local sources, record it as an information gap.
10. No Git write or remote Git operations.
11. No implementation and no Task 08.3 implementation activity.

This authorisation covers this assessment only. Stop if the inspection cannot be done within these boundaries.

---

## Objective

Assess whether the approved RAA design needs Plugin packaging now, compare four packaging and distribution options, and recommend a disposition for HD-11.

HD-11 is the learning guide's label for this question. No HD-11 record exists in this repository. The disposition you propose is a recommendation for the reviewer, not a decision. A recommendation is not an approved decision.

Use the repository, the installed Claude Code version and locally available documentation as the evidence. Do not assume any proposed Skill or Plugin already exists.

## Business context

Guided Payroll Activation remains the project. It is a documents-and-diagrams repository for improving bulk guided activation of employee profiles in a payroll management system, with three target metrics (65 percent faster activation, 75 percent fewer support touchpoints per 1,000 activations, and a 99.8 percent first-time-right rate). The RAA is engineering-time tooling that helps a person inspect this repository's governance, specifications, traceability and gaps (RAA-D1, HRD-010). It adds nothing to the payroll product and is not part of the activation solution. AI in the product only suggests, and people approve.

Judge each packaging option by what it does for the people working on these documents. A Plugin is justified only if it solves a real current need of this project, not because it is possible. The payroll product, its Google Cloud stack proposal (DEC-022) and the business decisions in BIZ-005 are not part of this assessment.

## Governing context

Use the current repository state as the source of truth. The learning guide cites identifiers from another project, a banking customer onboarding repository. Use these equivalents:

| Guide reference | Use in this repository |
| :-- | :-- |
| CLAUDE.md, GOV-001 | CLAUDE.md and docs/governance/GOV-001-decision-and-baseline-log.yaml |
| GOV-002 | There is no GOV-002. GOV-001 is the only governance record. PCRs live in the documents that define them, for example validation/task-01-completion-record.md and ARC-007. Treat "GOV-001 and GOV-002 remain the governance authorities" as "GOV-001 remains the governance authority (HRD-012)" |
| Task 8.1 and Task 8.2 validation reports | The Task 08.1 assessment, docs/harness/task-08-1-engineering-harness-baseline-assessment.md, and the HD-01 reconciliation recorded in GOV-001 (HRD-002 to HRD-009, AUTH-001). No separate validation reports exist |
| HRD-027 to HRD-034 and their AUTH records | GOV-001 HRD-002, HRD-003 and HRD-010 to HRD-014, with AUTH-002 to AUTH-005 |
| RAA-D1 to RAA-D6 | GOV-001 HRD-010, with HRD-011 and AUTH-002 |
| HD-05 (Active-Scope Manifest) | GOV-001 HRD-012 and AUTH-003: the manifest is deferred and GOV-001 stays the single source of authority for scope |
| HD-06 (Rules mechanism) | GOV-001 HRD-013 and AUTH-004: root CLAUDE.md only, unchanged. RAA constraints live in SKILL.md procedures and cite GOV-001 |
| HD-07 (Hook and script location) | GOV-001 HRD-014 and AUTH-005: no Hooks and no supporting scripts for the current RAA scope. HD-07a (scripts) is deferred until REPO-001 question 3 and E81-DR-06 are decided. HD-07b (Hook configuration) is deferred until a demonstrated control gap needs it |
| HD-11 | No record. This assessment proposes a disposition only |
| Relevant Task 6 unresolved decisions | SPEC-001 section 10.9 (elements dependent on open decisions) and E81-DR-12, which preserves the Task 06 and BIZ-005 decisions as outside the harness work. They concern the payroll product, not the RAA. Note any that affect packaging. State if none does |
| Task 8.3 and Task 8.4 remain unauthorised | In this repository, Task 08.3 implementation, meaning building the RAA or any RAA capability, is the unauthorised work (HRD-010 exclusions, AUTH-005). Task 08.3 here was also the governance-recording prompt, and Task 08.4 was the HD-05 assessment. Both are complete as assessments or records. Keep implementation unauthorised |
| Task 9, 13, 14 and 15 | Only Task 09 (Agent SDK) is named in GOV-001. Tasks 13 to 15 (evaluation harness, feedback, production hardening) appear in the learning guide but in no repository document. Treat them as roadmap references from the guide (A) and say so |

Also use the Task 08.1 assessment: E81-F-10 (an empty enabledPlugins map in the launcher settings), E81-F-17 to E81-F-19 (skills, plugins and plugin MCP servers), Deliverable 7 (plugins and integration proposal), E81-DR-01, E81-DR-06, E81-DR-09 and E81-DR-11, and REPO-001 question 5 (where approvals and review decisions are recorded, given that no authorisation register exists). The assessment found three synced Anthropic catalogue Plugins (design, engineering and productivity) whose MCP connectors fail with a proxy 403 or need authentication, and none is a working integration. HRD-012 to HRD-014 record managed hooks from zscaler-ai-protect, whose effect is unknown.

The RAA design is limited to reviewed, text-only Skills and Rules in the main session (RAA-D1, RAA-D3). RAA-D3 excludes validator and check scripts, and HRD-014 excludes Hooks and supporting scripts for the current scope. RAA-D5 keeps reports in the session. RAA-D2 and HRD-013 say CLAUDE.md needs no change.

## Pre-checks

1. Confirm the session mode, and stop if it is Auto mode.
2. Confirm the repository path, and run a read-only Git status. Record any files already modified or untracked.
3. Confirm that GOV-001 holds HRD-002, HRD-003, HRD-010 to HRD-014 and AUTH-002 to AUTH-005. If any is missing, stop and report.
4. Confirm that no Plugin has been approved for the RAA and that no .claude/ directory or project-level Plugin configuration exists. Do not assume this. Report what you find.
5. Record the Claude Code version and where you ran. HRD-013 notes that the CLI on PATH was 2.1.332 and the VS Code extension bundled 2.1.335, and HRD-014 notes the cloud environment was not re-verified. Note which one you are, and any difference.

## Assessment activities

### A. Approved baseline

Read CLAUDE.md, GOV-001, the Task 08.1 assessment, REPO-001 (sections 9 to 14 and the review questions) and README.md. Confirm the following, citing records:

- The RAA is an engineering-time harness capability operating within the main Claude Code session (RAA-D1).
- It uses reviewed Rules and text-only SKILL.md procedures, and RAA constraints sit in the Skills (RAA-D3, HRD-013).
- No standalone application or autonomous agent is approved (RAA-D1).
- No validator or check scripts, Hooks or dependency installations are approved (RAA-D3, HRD-014).
- RAA reports stay session-only (RAA-D5).
- GOV-001 is the single source of authority (HRD-012).
- No Plugin is approved for the RAA.
- Task 08.3 implementation remains unauthorised.

### B. Installed Claude Code environment

From the installed version and local documentation only, determine: what Plugins are and how they are packaged (manifest file and location, directory conventions, and which component types a Plugin can carry); how Plugin Skills, Hooks, Rules and MCP servers are bundled; whether a Plugin can be project-local or only user-level, and how a marketplace or other source is used; how Plugins are enabled, disabled, updated and distributed; whether installing or enabling a Plugin adds permissions, execution paths, network access or dependencies; and how managed or organisational settings restrict Plugins. Inspect the existing repository structure and list any current Plugin configuration at project level. List the Plugins already present at user and managed level, by name and enabled state only. Do not assume a capability because another version or environment has it. Mark each point C, W, A, G, D or P.

### C. Compare the four options

- Option A, no Plugin: keep the RAA as project-level root CLAUDE.md and text-only Skills. Consistent with HRD-013.
- Option B, project-local Plugin: package the RAA inside this repository.
- Option C, external or shared Plugin: package the RAA for reuse across projects or teams.
- Option D, hybrid: keep project-specific governance in CLAUDE.md and GOV-001 and distribute reusable RAA procedures through a Plugin.

For each option, assess:

- Fit with the approved RAA design (RAA-D1 to RAA-D6).
- Governance and authorisation implications, and whether it needs a new GOV-001 record or a CLAUDE.md change (RAA-D2).
- Security and least privilege (HRD-002), including the connector and MCP exposure found in E81-F-18 and E81-F-19.
- Compliance with the CLAUDE.md documents-only rule, and with the open REPO-001 question 3 and E81-DR-06 on code entering the repository.
- Portability and reuse, and whether any real second project or team exists.
- Maintainability, versioning and change control.
- Installation and dependency requirements.
- Risk of creating a second source of governance authority beside GOV-001 (HRD-012).
- Whether it adds complexity the current stage does not need.

Note that a project-local Plugin would sit outside the documents-only identity unless REPO-001 question 3 is decided, and that any Plugin that bundles Hooks or scripts conflicts with HRD-014 unless that disposition changes. Do not assume any option is approved.

### D. Future architecture

Consider the programme boundaries and say whether Plugin packaging is needed now or should wait for clearer reuse, distribution or integration needs:

- Task 08: Rules, Skills, Hooks and Plugins, as now scoped by HRD-010 and HRD-012 to HRD-014.
- Task 09: Agent SDK and the agentic engineering loop (excluded by HRD-010).
- Tasks 13 to 15 (evaluation harness, feedback and improvement, production hardening and observability): guide references only, as noted above.

Do not treat a future possibility as an existing implementation. Do not decide any of these tasks.

### E. Unresolved dependencies

Assess explicitly, without resolving any of them:

- Whether the current RAA design needs a Plugin at all, given RAA-D1, RAA-D3 and HRD-013.
- Whether HD-11 can be decided independently of REPO-001 question 3, E81-DR-06 and HD-07a.
- Whether the Plugin question depends on the open Hook decisions (HD-07b, E81-DR-05, E81-DR-07), given that Plugins can carry Hooks.
- How the three synced catalogue Plugins and the managed zscaler-ai-protect hooks interact with any option, and whether the RAA would inherit their connector exposure.
- Whether REPO-001 question 5 (no authorisation register) affects who approves a Plugin.
- Whether any option needs a change to CLAUDE.md, README.md or REPO-001.
- Whether Plugin behaviour differs between the CLI and the VS Code extension versions, and whether the cloud environment differs from the local one.

### F. Recommendation

Recommend the simplest arrangement that respects existing governance, adds no second authority, supports the approved RAA design, adds no unauthorised execution or dependency, and can be verified before implementation. Explain:

1. Why it best fits the approved RAA design.
2. What capabilities the RAA needs now.
3. What a Plugin would add beyond them.
4. The risks and costs it would create.
5. What evidence would justify reconsidering the decision later, for example a second project or team that needs the same Skills, a decision to allow code in the repository, or a stable Skill set that has been tested in sessions.

State whether HD-11 should be decided now, deferred, or split into separate decisions. Provide proposed HD-11 decision wording for the reviewer.

## Report format

Produce a concise HD-11 assessment report. Keep it to what the reviewer needs, with tables where they help.

1. Executive recommendation.
2. Assessment scope and environment.
3. Verified repository and governance evidence (confirmed evidence).
4. Verified Claude Code capabilities, version and environment.
5. Options comparison.
6. Security and governance implications.
7. Risks and limitations.
8. Dependencies and information gaps, in priority order.
9. Recommended option and rationale.
10. Proposed HD-11 decision wording, for the reviewer to decide.
11. Exact decisions requiring human approval.
12. Recommended next step.
13. Confirmation that no files, Plugins, settings, permissions or Git state were changed.

Classify conclusions with these labels, consistent with the Task 08.1 assessment and the Task 08.6 prompt:

- C, Confirmed.
- W, Working baseline.
- A, Assumption.
- G, Information gap.
- D, Decision required.
- P, Proposed interpretation.

## Governance rules

- Do not create an HRD, AUTH or PCR record, and do not edit GOV-001.
- Do not close HD-11, REPO-001 question 3, REPO-001 question 5, E81-DR-05, E81-DR-06 or E81-DR-07, and do not present a recommendation as an approved decision.
- Do not claim that a Plugin exists or is supported by the installed version unless it is verified from local evidence.
- Do not assume unsupported Claude Code behaviour.
- Keep Task 08.3 implementation, and Task 09 onward, unauthorised. This assessment grants no implementation authorisation.

## Stop condition

Return the report in the session and stop. The reviewer decides HD-11, and any record of that decision is a separate, authorised GOV-001 update.
