# TASK 08.1 HUMAN AUTHORISATION

I authorise Task 08.1, Engineering Harness Baseline Assessment and Architecture Planning, for the guided-payroll-activation repository, subject to the following restrictions:

1. Read-only inspection of the guided-payroll-activation repository and the accessible engineering environment.
2. Response-only analysis, findings, architecture proposals and readiness recommendations.
3. Preservation of the Task 07 working baseline (docs/repository/REPO-001-repository-architecture-and-maps.md) and all unresolved Task 06 decisions.
4. No permission policy or Claude Code permission-mode decision is assumed. These remain decisions requiring approval.
5. No repository file creation, modification, deletion, movement or renaming.
6. No scratch files or temporary files written to disk.
7. No dependency, package, plugin or tool installation or modification, including through npx.
8. No settings, permissions, environment variable or configuration changes.
9. No execution of hooks, plugins, generators, builds or deployment operations.
10. No Git write operations or remote Git operations.
11. No implementation, validation execution, or Task 08.2 or Task 09 activity.

All findings must distinguish confirmed evidence, working baselines, assumptions, information gaps, decisions requiring approval and proposed interpretations.

This authorisation applies only to Task 08.1 and does not authorise any subsequent implementation activity. The activity must stop if the required inspection cannot be performed within these boundaries.

---

# TASK 08.1: ENGINEERING HARNESS BASELINE ASSESSMENT AND ARCHITECTURE PLANNING

Programme: AI-Native Engineering, Guided Payroll Activation
Phase: Phase 3, Engineering Harness and Controlled Execution
Task: 08.1
Mode: read-only environment assessment and response-only architecture planning

## 1. Purpose

Conduct a read-only assessment of the guided-payroll-activation repository and its engineering environment, to establish the factual baseline for Task 08, Engineering Harness: Rules, Skills, Hooks and Plugins.

Based on verified findings, prepare a proposed Engineering Harness architecture and a structured readiness assessment.

The purpose is to understand the current state before recommending any engineering change. This is an assessment and planning activity. It is not an implementation task.

## 2. Governing principles

1. Inspect before proposing.
2. Evidence before assumptions.
3. Preserve the existing repository architecture and governance.
4. Do not introduce implementation requirements without evidence or an explicitly labelled proposal.
5. Preserve all unresolved Task 06 decisions.
6. Distinguish existing capabilities from proposed capabilities.
7. Distinguish documented configuration from technically verified configuration.
8. Do not interpret a proposed architecture as implementation authorisation.
9. Do not infer that an installed tool is configured, enabled or approved for governed use.
10. Do not treat a successful inspection or validation as formal human approval.

## 3. Authoritative context and preservation requirements

Use the following as the starting context, subject to verification against the current workspace:

- Repository identity: Guided Payroll Activation, product discovery documentation for bulk guided activation of employee profiles in a payroll management system. CLAUDE.md describes it as documents and diagrams only, with no application code, build or tests.
- Reported repository root in REPO-001: C:/Lahiru/AI/git/guided-payroll-activation, on branch claude/magical-mayer-itgbof. Work has also been done in other environments, including cloud sessions, so the active workspace may differ.
- Task 07 reconnaissance report: docs/repository/REPO-001-repository-architecture-and-maps.md, version 0.1, accepted as the working reconnaissance baseline for Task 08.1 and not formally approved. Preserve its stated scope and limitations.
- Task 07 findings to preserve, as REPO-001 records them: R07-F-01 to R07-F-12, including the absence of Claude Code configuration (.claude), skills, hooks, tests, CI, schema files and committed validators; validation tooling kept outside the repository, so no check can be re-run from it (R07-F-04); the DEC-022 decision recorded only in AI-authored documents (R07-F-05); the identifier collisions and the growing number of local prefixes (R07-F-06 to R07-F-09, R07-F-11); and the branch-pinned links in the HTML overview (R07-F-12).
- Task 07 review questions, all still open: REPO-001 section 14, questions 1 to 6.
- Permission policy and permission modes: this repository records no decision on a least-privilege permission policy, or on which Claude Code permission modes apply to inspection, design or implementation work. Treat both as decisions requiring approval (D). Earlier task reports record that the permission system blocked npx downloads in at least one local environment (validation/task-02-completion-record.md and the SOL-005 and SOL-006 validation notes). This is report-level evidence about one environment, not a verified configuration.
- Hook evidence to verify: one earlier cloud session showed a stop hook that asked for untracked files to be committed and pushed. This is not recorded in the repository and may not apply to the active environment. Verify whether any such hook is configured here, without running it, and assess how it would interact with read-only tasks.

### 3.1 Task 06 decisions that must remain open

Do not resolve, rename, close or silently reinterpret:

- Identifier-prefix registration (Task 06 handover item 1; REPO-001 section 11).
- Specification catalogue location (item 2).
- Schema and validator placement (item 3).
- Schemas for the eight upstream specification types (item 4).
- Adoption of SPEC-001 version 0.2 and its local decisions SP-D-01 (YAML and the envelope), SP-D-02 (accessibility and responsive requirements) and SP-D-03 (the 15-screen boundary) (item 5).

Also preserve the SPEC-001 section 13 open-items register, the three UISpec schema review points recorded in docs/specifications/uispec-contract-overview.html, the unapplied proposed changes (PCR, EPC, SPC, IPC, DPC and DGC), and the open business decisions in BIZ-005 (for example DEC-006, DEC-007 and DEC-008).

The eight upstream specification types plus one integrated UISPEC remain the working direction. Do not claim that it has been approved. The question in R07-F-02, whether validation rule V-02's "nine allowed values" reads as a ninth peer type, stays open.

## 4. Authorisation and execution boundary

This task is restricted to:

- Read-only inspection of the guided-payroll-activation repository and the available engineering environment.
- Analysis of existing instructions, configuration, documented tools and controls.
- Response-only architecture proposals and assessment reports.

Explicitly prohibited:

- Creating, modifying, deleting, moving or renaming repository files.
- Creating scratch files, temporary files, reports, diagrams, maps or scripts written to disk.
- Modifying CLAUDE.md, README.md, REPO-001 or any other governance or project file.
- Installing, uninstalling, updating or upgrading dependencies, packages, tools, plugins or extensions, including through npx.
- Changing environment variables, settings, permissions, access controls or application configuration.
- Running setup scripts, generators, builds, deployments or configuration migrations.
- Running hooks or activating plugins.
- Git write or remote operations, including checkout, branch creation, staging, commit, merge, reset, rebase, push, pull and fetch.
- Accessing remote systems or external services to test integrations.
- Beginning Task 08.2 or Task 09.
- Claiming that implementation, validation, configuration or deployment has occurred.

CLAUDE.md tells contributors to push to the assigned branch. That instruction does not apply to this read-only task. Report the difference rather than following it.

When inspecting user-level or session-level configuration (for example Claude Code settings files or connector lists), record only names, structure and scope. Never print secret values, tokens, keys or credentials.

If an inspection would require a prohibited action, record it as an information gap and stop that inspection. Do not request broader permissions during this task; report any additional permission needed as a recommendation for a separate human decision.

## 5. Workstream A: Repository and environment identity

Establish:

1. The current working directory and repository identity.
2. Whether the root reported in REPO-001 is the active workspace.
3. The current branch and HEAD, through read-only Git inspection if available.
4. Working-tree status.
5. The top-level and relevant nested directory structure.
6. The existing engineering instructions and governance documents.
7. The Task 07 repository maps and reconnaissance evidence in REPO-001.

Identify differences between the current environment and the REPO-001 baseline, for example files added since REPO-001 was recorded. Do not assume the earlier state is unchanged.

For each finding record: finding ID (local to this response), observation, source or inspection method, evidence classification, confidence and limitations, and architectural relevance.

## 6. Workstream B: Existing engineering instructions and rules

Inspect the available engineering instructions, including:

- CLAUDE.md and README.md.
- Folder-level guidance such as docs/business/README.md.
- The task prompts in docs/prompts, which act as per-task rules.
- Governance and decision records (BIZ-005, the review decisions recorded in SOL-005 and SOL-007, and REPO-001).
- Any other verified instruction files in the repository or the accessible environment.

Assess:

1. Instruction hierarchy and scope.
2. Project-level and directory-level instruction inheritance, where the actual environment supports it.
3. Rule consistency and conflicts, for example CLAUDE.md's push instruction against the read-only task prompts.
4. Existing engineering constraints, including the writing-style and diagram rules in CLAUDE.md.
5. Existing security and governance instructions, including the AI boundary rules AIB-001 to AIB-012.
6. Existing human approval and permission requirements, including the stop-and-wait gates in each task prompt.
7. Differences between documented policy and observed configuration.

Do not invent a rule hierarchy where the environment does not establish one.

Produce a proposed logical Rules Architecture identifying existing rules, documented policies, gaps, potential rule categories, proposed organisation, conflict-resolution questions and human decisions required. Do not create or modify any rule file.

## 7. Workstream C: Existing skills and reusable engineering capabilities

Inspect whether skills or equivalent reusable instruction packages exist, in the repository and in the actual environment, not only under conventional directory names.

Determine:

- Whether a skills directory exists.
- Whether skills are documented or configured elsewhere, for example at user, organisation or plugin level.
- Whether skills have defined metadata, scope, inputs and outputs.
- Whether versioning or provenance is present.
- Whether permissions and execution boundaries are documented.
- Whether skills are distinguishable from general instructions, task prompts, scripts, agents and plugins.

Consider whether the repeated patterns in docs/prompts (the review-and-authorisation block, evidence labels, the stop condition, the validation and completion records) are candidates for reusable skills.

Prepare a proposed Skills Architecture. For each candidate skill identify: candidate ID, purpose, intended user or agent, inputs, expected outputs, preconditions, required permissions, governance constraints, dependencies, verification approach and evidence classification.

Do not claim that a proposed skill exists or is installed. Do not run, create, install or activate skills.

## 8. Workstream D: Hooks and controlled engineering execution

Inspect the actual environment for supported hook mechanisms and existing hook configuration.

Assess whether any lifecycle control is documented or technically present for:

- Before an engineering action.
- Before file modification.
- Before command execution.
- Before dependency installation.
- After file modification.
- After validation.
- Before Git operations.
- At the end of a session or turn.
- During evidence capture or governance checks.

For each potential hook, distinguish:

1. Documented concept.
2. Configuration present.
3. Configuration technically verified.
4. Execution behaviour tested.
5. Not present or not established.

Do not run hooks.

Prepare a proposed Hooks Architecture with: candidate hook ID, trigger or lifecycle event, intended control objective, inputs and outputs, permission requirements, failure behaviour, evidence generated, human approval dependency and technical verification required. Consider in particular controls that would keep read-only tasks read-only, and that would make validation reproducible from the repository (R07-F-04).

Do not claim that a hook enforces a policy merely because a document describes it.

## 9. Workstream E: Plugins and external integrations

Inspect the available documentation and configuration for plugins, extensions, MCP servers, connectors and other external engineering capabilities.

Distinguish:

- Installed plugin.
- Available plugin.
- Configured plugin.
- Connected plugin.
- Permissioned plugin.
- Operationally verified integration.

These are different states and must not be conflated. A connector listed by the environment but failing to connect, or requiring authentication, is not a working integration.

For each capability record: name and type, purpose, source of evidence, access permissions, data-access scope, execution capability, dependencies, security implications, governance implications and verification status. Take particular care with any capability that can reach external services or publish content, such as GitHub access or page publishing.

Prepare a proposed Plugins and Integration Architecture. Do not install, connect, authorise, activate or test any plugin or external integration.

## 10. Workstream F: Harness architecture and control model

Based on the verified findings from Workstreams A to E, prepare a proposed logical Engineering Harness architecture.

At minimum, consider the relationship between:

1. Engineering instructions and rules.
2. Reusable skills.
3. Hooks and lifecycle controls.
4. Plugins and external capabilities.
5. Engineering agents and their execution boundaries.
6. Human review and approval.
7. Evidence capture and validation.
8. Repository and Git governance.

Show how these elements could work together without assuming that they are already implemented.

Identify: design-time responsibilities, execution-time responsibilities, governance and control responsibilities, human approval boundaries, permission boundaries, evidence and traceability requirements, failure and exception handling, and configuration and environment dependencies.

Record the permission-policy and permission-mode questions as decisions requiring approval, with options. Do not introduce a new governance authority or approval role without evidence. Note that no authorisation register exists (REPO-001 section 9).

## 11. Workstream G: Task 07 and Task 06 dependency reconciliation

Map the proposed Task 08 architecture against:

- The Task 07 repository architecture and its physical and logical maps in REPO-001.
- CLAUDE.md and README.md.
- The governance records: BIZ-005, the review decisions in SOL-005 and SOL-007, ARC-007 and OPS-009.
- The Task 06 specification model in SPEC-001.
- The existing Task 06 schema proposal, examples and validation evidence (SPEC-001 sections 10.11 and 11).

Identify conflicts, dependencies and information gaps. Do not modify the Task 06 model to fit the Harness design. Do not close Task 06 decisions.

For each dependency identify: source identifier, description, current status, Task 08 relevance, whether it blocks planning, design or implementation, and the human decision or technical evidence required.

## 12. Evidence classification

Use the established taxonomy:

- C: Confirmed.
- W: Working baseline.
- A: Assumption.
- G: Information gap.
- D: Decision requiring approval.
- P: Local proposed interpretation.

Never silently promote P, A, G or D to C or W.

For every important statement, distinguish what the source says, what was directly inspected, what was technically verified, what is inferred, what is proposed and what remains unknown. A report claim, including REPO-001 and the project recap, is not independently verified evidence.

## 13. Required response deliverables

Return the following sections in the session response only.

Deliverable 1, Executive Baseline Assessment: the current repository and environment identity, existing engineering capabilities, major gaps, governance readiness, key risks and the Task 08 readiness conclusion.

Deliverable 2, Existing Capability Inventory: a structured inventory of rules, skills, hooks, plugins, integrations, agents, validators and related mechanisms, each with its evidence classification and verification status.

Deliverable 3, Proposed Engineering Harness Architecture: the logical architecture, component responsibilities, interactions and dependencies, governance and permission boundaries, human approval points and evidence flow. Use a text-based diagram in the response if useful. Do not create a diagram file.

Deliverable 4, Rules Architecture Proposal: existing rules, gaps, proposed logical categories and unresolved design decisions.

Deliverable 5, Skills Architecture Proposal: existing skills, candidate skills, required metadata and governance boundaries.

Deliverable 6, Hooks Architecture Proposal: existing hook mechanisms, candidate controls, lifecycle events and technical verification requirements.

Deliverable 7, Plugins and Integration Proposal: existing capabilities, configuration and permission evidence, candidate integrations and associated risks.

Deliverable 8, Governance and Security Assessment: least privilege, human authorisation, separation of inspection and implementation, agent execution permissions, external data access, secret and credential handling, auditability and evidence, configuration integrity, failure handling and traceability.

Deliverable 9, Task 06 and Task 07 Dependency Register: all open decisions and carry-forward items, with Task 08 dependencies identified and none resolved.

Deliverable 10, Task 08 Readiness and Human Decision Register: each issue classified as ready for design, requires clarification, requires human decision, requires technical verification, blocks implementation, or outside Task 08.1 scope.

Deliverable 11, Proposed Task 08 Execution Roadmap: subsequent Task 08 activities, their prerequisites, expected outputs and approval gates. Do not run any subsequent activity.

Deliverable 12, Execution Boundary and Integrity Statement: what was inspected and not inspected, the commands or methods used, whether any files were created or changed, whether settings, permissions or dependencies changed, whether any Git write or remote operation occurred, and what could not be verified. Do not claim the environment was unchanged unless the available evidence supports it.

Follow the repository writing style: professional, concise, active voice, no emojis, plain prose with simple headings, no bold or italics. Open with a summary of one or two sentences, and order recommendations by priority, highest first.

## 14. Acceptance criteria

The Task 08.1 assessment is complete only when:

1. The active repository and environment identity are established, or the uncertainty is explicitly recorded.
2. Existing capabilities are separated from proposed capabilities.
3. Rules, skills, hooks and plugins have been assessed independently.
4. The proposed Harness architecture has traceable evidence and explicit assumptions.
5. Human and technical permission boundaries are preserved.
6. The permission-policy and permission-mode questions are recorded as decisions requiring approval, not assumed.
7. All unresolved Task 06 decisions remain open.
8. The Task 07 findings, review questions and limitations are preserved.
9. Dependencies and blockers are clearly classified.
10. No prohibited file, configuration, installation or Git change has occurred.
11. The output is returned as a response-only assessment and proposal.
12. No Task 08 implementation or Task 09 activity is started.

## 15. Stop conditions

Stop the relevant inspection and report an information gap if:

- The active repository cannot be identified.
- Access requires elevated permissions.
- Inspection would modify files or settings.
- A required capability is inaccessible.
- A command could trigger a write, installation, external connection or execution.
- The environment differs materially from the REPO-001 baseline.
- A decision is required to continue safely.

Do not resolve these conditions through assumptions or unilateral changes.

After the deliverables, STOP. Await human review and a separate, specific authorisation for any next step.
