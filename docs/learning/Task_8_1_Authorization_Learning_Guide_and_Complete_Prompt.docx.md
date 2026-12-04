# **Task 8.1 — Authorization Learning Guide**

**Engineering Harness Baseline Assessment and Architecture Planning**

**Purpose:** Understand the proposed Task 8.1 scope, learn what the authorization permits and prohibits, and provide the complete execution prompt and proposed human authorization wording in one reusable guide.

| IMPORTANT STATUS: This document is a learning and authorization-preparation guide. Task 8.1 has NOT been authorized or executed by creating this guide. The human authorization wording below is proposed for the user to review and explicitly approve. |
| :---- |

# **1\. Where Task 8.1 fits**

Task 7 — Repository Architecture and Repository Maps — has completed its human review and is retained as a working reconnaissance baseline. Task 8 is the Engineering Harness phase, covering Rules, Skills, Hooks and Plugins. Task 8.1 is the initial assessment and planning activity within Task 8\.

| Stage | Purpose | Status |
| :---- | :---- | :---- |
| Task 7 | Repository architecture and repository maps | Review closed; findings retained as working baseline |
| Task 8.1 | Read-only baseline assessment and response-only architecture planning | Proposed; pending explicit authorization |
| Task 8.2+ | Further Harness design or implementation activities | Not authorized |
| Task 9 | Agent SDK and Agentic Engineering Loop | Not authorized |

# **2\. What is an Engineering Harness?**

In this programme, the Engineering Harness is the governed environment around AI-assisted engineering work. It is intended to organize engineering instructions, reusable capabilities, lifecycle controls and external integrations, while preserving human authorization, permission boundaries and evidence.

* **Rules —** Instructions and constraints that describe how engineering work should be performed and what boundaries must be respected.  
* **Skills —** Reusable packages of task-specific guidance or capability. A skill does not independently grant permission to modify files or systems.  
* **Hooks —** Potential lifecycle-triggered controls. Their presence in documentation does not prove they are configured, active or technically enforcing a policy.  
* **Plugins and integrations —** External or extended capabilities. Availability, installation, configuration, connection, permission and operational verification are distinct states.  
* **Human governance —** The approval and authorization boundaries that determine which actions may proceed, by whom and under what conditions.  
* **Evidence —** The records that support claims about what exists, what was inspected, what was tested and what remains unknown.

# **3\. What Task 8.1 is intended to accomplish**

Task 8.1 has two tightly bounded parts:

1. Baseline assessment: inspect the explicitly authorized repository and accessible engineering environment using read-only methods, and establish what is actually present.  
2. Architecture planning: use the evidence to propose a logical Harness architecture and identify gaps, dependencies, risks and human decisions.

The output is an assessment and proposal returned in the session response. It is not a repository deliverable, configured Harness, implementation, or validation result.

# **4\. Understand the authorization boundaries**

| Permission category | Meaning in Task 8.1 | Example |
| :---- | :---- | :---- |
| Read-only inspection | May observe existing state without changing it. | Read CLAUDE.md, inspect directory structure, read existing configuration. |
| Response-only analysis | May reason about inspected evidence and return findings or proposals in the chat. | Recommend a candidate hook architecture in the response. |
| Repository writes | Not permitted. | Create a rules file, edit README.md, add a skill directory. |
| Temporary/scratch writes | Not permitted. | Write a scan script, temporary report, generated diagram or cache file. |
| Installation and updates | Not permitted. | Install a package, plugin, CLI tool or extension. |
| Settings and permissions | Not permitted. | Change Claude Code settings, environment variables, access scopes or permissions. |
| Execution and activation | Not permitted. | Run hooks, plugins, generators, builds, deployments or integration tests. |
| Git operations | No Git write or remote operations. | No checkout, branch, add, commit, merge, push, pull or fetch. |
| Later tasks | Not authorized by Task 8.1. | No Task 8.2 implementation or Task 9 activity. |

# **5\. Preserve Task 6 and Task 7 governance context**

## **5.1 Task 6 architecture direction**

Retain the eight-upstream-specification-types-plus-one-integrated-UISPEC model as the accepted working direction. Do not claim that it has replaced the repository's nine-family Task 6 model, and do not claim that SAD-011 or SAD-012 has been revised or approved.

The following Task 6 decisions must remain open:

* D-T6-02 — Identifier registration.  
* D-T6-03 — Specification artefact location.  
* D-T6-05 — Schema and validator location.  
* D-T6-07 — Upstream payload schemas.  
* D-T6-08 — Adoption of v0.2 corrections.  
* J-5 — Disposition vocabulary.  
* J-6 — AI content representation.  
* J-7 — Correction mechanism.  
* J-8 — Remaining Task 6 governance decisions.

## **5.2 Task 7 working baseline**

Use Task 7 findings as a working reconnaissance baseline, preserving the report's stated scope and limitations. A report claim about repository state is not the same as an independently re-performed inspection. If the active environment differs from the Task 7 report, record the difference rather than assuming either state.

## **5.3 H-01 and H-03**

* H-01: least-privilege permission policy accepted as a design decision; technical verification remains pending.  
* H-03: Plan mode for inspection/design; Default mode with permission prompts for separately authorized implementation/validation. Auto Mode remains excluded for governed work until the environment mismatch is resolved.

These are design decisions, not evidence that the relevant settings have been configured or verified.

# **6\. How to classify evidence**

| Class | Meaning |
| :---- | :---- |
| **C** | Confirmed — directly supported by reliable evidence. |
| **W** | Working baseline — accepted for current working purposes, but not necessarily formally approved. |
| **A** | Assumption — plausible but not established. |
| **G** | Information gap — evidence is missing or insufficient. |
| **D** | Decision requiring approval — a human decision remains outstanding. |
| **P** | Local proposed interpretation — a proposal, not an established baseline. |

Do not silently promote P, A, G or D to C or W. For important claims, distinguish what the source says, what was directly inspected, what was technically verified, what is inferred, what is proposed and what remains unknown.

# **7\. Workstreams in the Task 8.1 prompt**

**A — Repository and environment identity:** Confirm the active workspace, repository identity, branch/HEAD and working-tree status through read-only inspection; compare with Task 7\.

**B — Rules:** Inspect instruction files and governance records; assess hierarchy, scope, conflicts and the difference between documented rules and enforceable controls.

**C — Skills:** Determine whether reusable skills exist and how their scope, inputs, outputs, provenance and permissions are represented.

**D — Hooks:** Inspect documented and configured lifecycle controls without executing them; distinguish concepts, configuration, verification and tested behaviour.

**E — Plugins and integrations:** Separate available, installed, configured, connected, permissioned and operationally verified states.

**F — Harness architecture:** Propose how Rules, Skills, Hooks, Plugins, agents, human approvals and evidence could work together.

**G — Task 6/7 dependency reconciliation:** Map dependencies and conflicts while preserving unresolved Task 6 decisions and Task 7 limitations.

# **8\. Expected outputs and acceptance criteria**

The execution prompt requires twelve response-only deliverable sections:

3. Executive Baseline Assessment.  
4. Existing Capability Inventory.  
5. Proposed Engineering Harness Architecture.  
6. Rules Architecture Proposal.  
7. Skills Architecture Proposal.  
8. Hooks Architecture Proposal.  
9. Plugins and Integration Proposal.  
10. Governance and Security Assessment.  
11. Task 6 and Task 7 Dependency Register.  
12. Task 8 Readiness and Human Decision Register.  
13. Proposed Task 8 Execution Roadmap.  
14. Execution Boundary and Integrity Statement.

Completion requires evidence-based inventory, clear separation of existing and proposed capabilities, preserved permissions and unresolved decisions, and no prohibited changes or subsequent-task execution.

# **9\. Stop conditions**

Stop the relevant inspection and record an information gap if the repository cannot be identified, access requires elevated permissions, inspection risks changing state, a required capability is inaccessible, a command could trigger a prohibited action, or the environment materially differs from the Task 7 baseline. Do not solve a stop condition by assuming facts or changing permissions.

# **10\. Proposed human authorization**

The following wording is reproduced as the proposed authorization for the user to review and explicitly approve. Preparing this guide does not itself constitute approval.

I authorize Task 8.1 — Engineering Harness Baseline Assessment and Architecture Planning — subject to the following restrictions:

1\. Read-only inspection of the explicitly identified repository and accessible engineering environment.

2\. Response-only analysis, findings, architecture proposals and readiness recommendations.

3\. Preservation of the Task 7 working baseline and all unresolved Task 6 decisions.

4\. Retention of H-01 and H-03 as design decisions only, pending technical verification.

5\. No repository file creation, modification, deletion, movement or renaming.

6\. No scratch files or temporary files written to disk.

7\. No dependency, package, plugin or tool installation or modification.

8\. No settings, permissions, environment variable or configuration changes.

9\. No execution of hooks, plugins, generators, builds or deployment operations.

10\. No Git write operations or remote Git operations.

11\. No implementation, validation execution or Task 8.2/Task 9 activity.

All findings must distinguish confirmed evidence, working baselines, assumptions, information gaps, decisions requiring approval and proposed interpretations.

This authorization, if approved, applies only to Task 8.1 and does not authorize any subsequent implementation activity.

The activity must stop if the required inspection cannot be performed within these boundaries.

# **11\. Authorization checklist for the human reviewer**

* ☐ I understand that Task 8.1 is assessment and planning, not implementation.  
* ☐ I accept read-only inspection and response-only outputs as the permitted scope.  
* ☐ I understand that no scratch or temporary files may be written.  
* ☐ I understand that no installations, settings, permissions or configuration changes are permitted.  
* ☐ I understand that no hooks, plugins, generators, builds or deployments may be executed.  
* ☐ I understand that no Git write or remote operations are permitted.  
* ☐ I confirm that Task 6 unresolved decisions must remain open.  
* ☐ I confirm that H-01 and H-03 remain design decisions pending technical verification.  
* ☐ I understand that Task 8.2 and Task 9 are outside this authorization.  
* ☐ I understand that explicit approval must be provided before the proposed prompt is executed.

# **12\. Complete Task 8.1 execution prompt**

The following is the complete proposed prompt for the authorized operator. It is included in full so the learning guide can be used as a standalone reference. Do not execute it until the human authorization is explicitly granted.

## **TASK 8.1 — ENGINEERING HARNESS BASELINE ASSESSMENT AND ARCHITECTURE PLANNING**

Programme: AI-Native Engineering  
Phase: Engineering Harness and Controlled Execution  
Task: 8.1  
Mode: READ-ONLY ENVIRONMENT ASSESSMENT \+ RESPONSE-ONLY ARCHITECTURE PLANNING  
Status: Proposed prompt — pending explicit human authorization

## **1\. Purpose**

Conduct a read-only assessment of the existing AI-Native Engineering repository and engineering environment to establish the factual baseline for Task 8: Engineering Harness: Rules, Skills, Hooks and Plugins.

Based on verified findings, prepare a proposed Engineering Harness architecture and a structured readiness assessment.

The purpose is to understand the current state before recommending any engineering changes.

This is an assessment and planning activity. It is not an implementation task.

## **2\. Governing principles**

1\. Inspect before proposing.  
2\. Evidence before assumptions.  
3\. Preserve existing repository architecture and governance.  
4\. Do not introduce implementation requirements without evidence or an explicitly labelled proposal.  
5\. Preserve all unresolved Task 6 decisions.  
6\. Distinguish existing capabilities from proposed capabilities.  
7\. Distinguish documented configurations from technically verified configurations.  
8\. Do not interpret a proposed architecture as implementation authorization.  
9\. Do not infer that an installed tool is configured, enabled, or approved for governed use.  
10\. Do not treat a successful inspection or validation as formal human approval.

## **3\. Authoritative context and preservation requirements**

Use the following as the starting context, subject to verification against the current workspace:

\- Repository identity: Business-First AI-Native Customer Onboarding Application.  
\- Reported repository root: C:/Users/LBALASURIYA/Documents/2026/ai-native-customer-onboarding-banking.  
\- Task 7 reconnaissance report and its stated limitations.  
\- Task 7 human review directions:  
  \- GOV-001 modification: verified at the governance-record level.  
  \- Task 6 architecture: retain eight upstream specification types plus one integrated UISPEC as the working direction.  
  \- Task 7 findings: accepted as a working reconnaissance baseline.  
\- H-01: least-privilege permission policy accepted as a design decision, subject to technical verification.  
\- H-03: Plan mode for inspection and design; Default mode with permission prompts for separately authorized implementation and validation. Auto Mode must not be used for governed work until the environment mismatch is resolved.

3.1 Task 6 decisions that must remain open

Do not resolve, rename, close, or silently reinterpret:  
\- D-T6-02 — Identifier registration.  
\- D-T6-03 — Specification artefact location.  
\- D-T6-05 — Schema and validator location.  
\- D-T6-07 — Upstream payload schemas.  
\- D-T6-08 — Adoption of v0.2 corrections.  
\- J-5 — Disposition vocabulary.  
\- J-6 — AI content representation.  
\- J-7 — Correction mechanism.  
\- J-8 — Remaining Task 6 governance decisions.

Also preserve the Task 6 carry-forward items and unresolved source findings identified in the prior Task 6 and Task 7 reports.

The retained eight-plus-one model is a working architectural direction. Do not claim that it has replaced the repository's nine-family Task 6 model or that SAD-011/SAD-012 have been formally revised or approved.

## **4\. Authorization and execution boundary**

This task is restricted to:  
\- Read-only inspection of the explicitly authorized repository and available engineering environment.  
\- Analysis of existing instructions, configurations, documented tools and controls.  
\- Response-only architecture proposals and assessment reports.

Explicitly prohibited:  
\- Create, modify, delete, move or rename repository files.  
\- Create scratch files, temporary files, reports, diagrams, maps/scripts written to disk.  
\- Modify GOV-001, GOV-002, README.md, CLAUDE.md or any other governance or project file.  
\- Install, uninstall, update or upgrade dependencies, packages, tools, plugins or extensions.  
\- Change environment variables, settings, permissions, access controls or application configuration.  
\- Execute setup scripts, generators, build commands, deployment commands or configuration migrations.  
\- Execute hooks or activate plugins.  
\- Perform Git write operations, including checkout, branch creation, staging, commit, merge, reset, rebase, push, pull or fetch.  
\- Access remote systems or external services to test integrations.  
\- Begin Task 8.2 or Task 9\.  
\- Claim implementation, validation, configuration or deployment has occurred.

If an inspection would require a prohibited action, record it as an information gap and stop that inspection.

Do not request broader permissions during the execution of this task. Report the additional permission required as a recommendation for a separate human decision.

## **5\. Workstream A — Repository and environment identity**

Establish:  
1\. Current working directory and repository identity.  
2\. Whether the reported repository root is the active workspace.  
3\. Current branch and HEAD, using read-only Git inspection if available.  
4\. Working-tree status.  
5\. Existing top-level and relevant nested directory structure.  
6\. Existing engineering instructions and governance documents.  
7\. Existing Task 7 repository map and reconnaissance evidence.

Identify differences between the current environment and the Task 7 reported baseline.

Do not assume that the previous repository state remains unchanged.

For each finding, record:  
\- Finding ID.  
\- Observation.  
\- Source or inspection method.  
\- Evidence classification.  
\- Confidence and limitations.  
\- Architectural relevance.

## **6\. Workstream B — Existing engineering instructions and rules**

Inspect the available engineering instructions, including relevant files such as:  
\- CLAUDE.md.  
\- README.md.  
\- Applicable project-specific instructions.  
\- Existing governance and authorization records.  
\- Any other verified instruction files within the authorized repository.

Assess:  
1\. Instruction hierarchy and scope.  
2\. Project-level and directory-level instruction inheritance, where supported by the actual environment.  
3\. Rule consistency and potential conflicts.  
4\. Existing engineering constraints.  
5\. Existing security and governance instructions.  
6\. Existing human approval and permission requirements.  
7\. Differences between documented policy and observed configuration.

Do not invent a rule hierarchy where the environment does not establish one.

Produce a proposed logical Rules Architecture, identifying:  
\- Existing rules.  
\- Existing documented policies.  
\- Observed gaps.  
\- Potential rule categories.  
\- Proposed rule organization.  
\- Conflict-resolution questions.  
\- Human decisions required.

Do not create or modify any rule files.

## **7\. Workstream C — Existing skills and reusable engineering capabilities**

Inspect whether skills or equivalent reusable instruction packages exist.

Consider the actual environment and repository, not just conventional directory names.

Determine:  
\- Whether a skills directory exists.  
\- Whether skills are documented or configured elsewhere.  
\- Whether skills have defined metadata, scope, inputs and outputs.  
\- Whether versioning or provenance is present.  
\- Whether permissions and execution boundaries are documented.  
\- Whether skills are distinguishable from general instructions, scripts, agents and plugins.

Prepare a proposed Skills Architecture.

For each candidate skill, identify:  
\- Candidate ID.  
\- Purpose.  
\- Intended user or agent.  
\- Inputs.  
\- Expected outputs.  
\- Preconditions.  
\- Required permissions.  
\- Governance constraints.  
\- Dependencies.  
\- Verification approach.  
\- Evidence classification.

Do not claim that a proposed skill exists or is installed.

Do not execute, create, install or activate skills.

## **8\. Workstream D — Hooks and controlled engineering execution**

Inspect the actual environment for supported hook mechanisms and existing configurations.

Assess whether any lifecycle controls are documented or technically present for:  
\- Before an engineering action.  
\- Before file modification.  
\- Before command execution.  
\- Before dependency installation.  
\- After file modification.  
\- After validation.  
\- Before Git operations.  
\- During evidence capture or governance checks.

For each potential hook, distinguish:  
1\. Documented concept.  
2\. Configuration present.  
3\. Configuration technically verified.  
4\. Execution behaviour tested.  
5\. Not present or not established.

Do not execute hooks.

Prepare a proposed Hooks Architecture with:  
\- Candidate hook ID.  
\- Trigger or lifecycle event.  
\- Intended control objective.  
\- Inputs and outputs.  
\- Permission requirements.  
\- Failure behaviour.  
\- Evidence generated.  
\- Human approval dependency.  
\- Technical verification required.

Do not claim that a hook enforces a policy merely because it is described in a document.

## **9\. Workstream E — Plugins and external integrations**

Inspect available documentation and configuration for plugins, extensions, MCP integrations and other external engineering capabilities.

Distinguish:  
\- Installed plugin.  
\- Available plugin.  
\- Configured plugin.  
\- Connected plugin.  
\- Permissioned plugin.  
\- Operationally verified integration.

These are different states and must not be conflated.

For each identified capability, record:  
\- Name and type.  
\- Purpose.  
\- Source of evidence.  
\- Access permissions.  
\- Data-access scope.  
\- Execution capability.  
\- Dependencies.  
\- Security implications.  
\- Governance implications.  
\- Verification status.

Prepare a proposed Plugins and Integration Architecture.

Do not install, connect, authorize, activate or test any plugin or external integration.

## **10\. Workstream F — Harness architecture and control model**

Based on verified findings from Workstreams A–E, prepare a proposed logical Engineering Harness architecture.

At minimum, consider the relationship between:  
1\. Engineering instructions and Rules.  
2\. Reusable Skills.  
3\. Hooks and lifecycle controls.  
4\. Plugins and external capabilities.  
5\. Engineering agents and their execution boundaries.  
6\. Human review and approval.  
7\. Evidence capture and validation.  
8\. Repository and Git governance.

Show how these elements could work together without assuming that they are already implemented.

Identify:  
\- Design-time responsibilities.  
\- Execution-time responsibilities.  
\- Governance and control responsibilities.  
\- Human approval boundaries.  
\- Permission boundaries.  
\- Evidence and traceability requirements.  
\- Failure and exception handling.  
\- Configuration and environment dependencies.

Preserve H-01 and H-03 as accepted design decisions only. Record their technical verification status separately.

Do not introduce a new governance authority or approval role without evidence.

## **11\. Workstream G — Task 7 and Task 6 dependency reconciliation**

Map the proposed Task 8 architecture against:  
\- Task 7 repository architecture.  
\- Task 7 physical and logical repository maps.  
\- Existing CLAUDE.md and README.md instructions.  
\- GOV-001 and GOV-002 governance structures.  
\- Task 6 specification model.  
\- Existing Task 6 schemas, examples and validation evidence, where present.

Identify conflicts, dependencies and information gaps.

Do not modify the Task 6 model to fit the Harness design.

Do not close Task 6 decisions.

For each dependency, identify:  
\- Source identifier.  
\- Description.  
\- Current status.  
\- Task 8 relevance.  
\- Whether it blocks planning, design or implementation.  
\- Required human decision or technical evidence.

## **12\. Evidence classification**

Use the established evidence taxonomy:  
\- C — Confirmed  
\- W — Working baseline  
\- A — Assumption  
\- G — Information gap  
\- D — Decision requiring approval  
\- P — Local proposed interpretation

Never silently promote P, A, G or D to C or W.

For every important statement, distinguish:  
\- What the source says.  
\- What was directly inspected.  
\- What was technically verified.  
\- What is inferred.  
\- What is proposed.  
\- What remains unknown.

A report claim is not independently verified evidence.

## **13\. Required response deliverables**

Return the following sections in the session response only.

Deliverable 1 — Executive Baseline Assessment  
Summarize current repository and environment identity, existing engineering capabilities, major gaps, governance readiness, key risks and Task 8 readiness conclusion.

Deliverable 2 — Existing Capability Inventory  
A structured inventory of Rules, Skills, Hooks, Plugins, integrations, agents, validators and related engineering mechanisms. For each item, show its evidence classification and verification status.

Deliverable 3 — Proposed Engineering Harness Architecture  
Provide logical architecture, component responsibilities, interactions and dependencies, governance and permission boundaries, human approval points and evidence flow. Use a text-based diagram in the response if useful. Do not create a diagram file.

Deliverable 4 — Rules Architecture Proposal  
Identify existing rules, gaps, proposed logical categories and unresolved design decisions.

Deliverable 5 — Skills Architecture Proposal  
Identify existing skills, candidate skills, required metadata and governance boundaries.

Deliverable 6 — Hooks Architecture Proposal  
Identify existing hook mechanisms, candidate controls, lifecycle events and technical verification requirements.

Deliverable 7 — Plugins and Integration Proposal  
Identify existing capabilities, configuration and permission evidence, candidate integrations and associated risks.

Deliverable 8 — Governance and Security Assessment  
Assess least privilege, human authorization, separation of inspection and implementation, agent execution permissions, external data access, secret and credential handling, auditability and evidence, configuration integrity, failure handling. Do not assert security compliance without supporting evidence.

Deliverable 9 — Task 6 and Task 7 Dependency Register  
Preserve all open decisions and carry-forward items. Identify Task 8 dependencies without resolving them.

Deliverable 10 — Task 8 Readiness and Human Decision Register  
Classify each issue as ready for design, requires clarification, requires human decision, requires technical verification, blocks implementation or outside Task 8.1 scope.

Deliverable 11 — Proposed Task 8 Execution Roadmap  
Recommend subsequent Task 8 activities, their prerequisites, expected outputs and approval gates. Do not execute any subsequent activity.

Deliverable 12 — Execution Boundary and Integrity Statement  
State what was inspected and not inspected; commands or methods used; whether any files were created or changed; whether settings, permissions or dependencies changed; whether any Git write or remote operation occurred; what could not be verified; and whether any activity exceeded the authorization boundary.

Do not claim that the environment was unchanged unless this is supported by the available evidence.

## **14\. Acceptance criteria**

Task 8.1 assessment is complete only when:  
1\. The active repository and environment identity are established or uncertainty is explicitly recorded.  
2\. Existing capabilities are separated from proposed capabilities.  
3\. Rules, Skills, Hooks and Plugins have been assessed independently.  
4\. The proposed Harness architecture has traceable evidence and explicit assumptions.  
5\. Human and technical permission boundaries are preserved.  
6\. H-01 and H-03 are carried forward accurately.  
7\. All unresolved Task 6 decisions remain open.  
8\. Task 7 findings and limitations are preserved.  
9\. Dependencies and blockers are clearly classified.  
10\. No prohibited file, configuration, installation or Git changes have occurred.  
11\. The output is returned as a response-only assessment and proposal.  
12\. No Task 8 implementation or Task 9 activity is initiated.

## **15\. Stop conditions**

Stop the relevant inspection and report an information gap if:  
\- The active repository cannot be identified.  
\- Access requires elevated permissions.  
\- Inspection would modify files or settings.  
\- A required capability is inaccessible.  
\- A command could trigger a write, installation, external connection or execution.  
\- The environment differs materially from the reported Task 7 baseline.  
\- A decision is required to continue safely.

Do not resolve these conditions through assumptions or unilateral changes.

END OF TASK 8.1 PROPOSED PROMPT

Human authorization is required before execution.

# **13\. Final reminder**

**Preparing the prompt is not authorizing its execution.** The user must explicitly approve the proposed Task 8.1 authorization before the operator begins the read-only assessment. That approval must not be interpreted as permission for Task 8.2, implementation, configuration changes or Task 9\.