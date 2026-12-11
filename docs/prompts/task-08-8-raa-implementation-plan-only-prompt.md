# Task 08.3 Implementation: Repository Assurance Assistant (RAA), Plan-Only Run

## 1. Objective

Plan the initial working version of the Repository Assurance Assistant (RAA) within the existing guided-payroll-activation repository. This run is plan-only. Run it in Plan mode (HRD-003), establish the baseline by read-only inspection, and prepare the implementation plan. Do not create any file. Stop after the plan.

The RAA will operate as an engineering-time capability within the existing Claude Code environment.

Its purpose is to examine the actual Guided Payroll Activation repository, assess repository structure, governance compliance, specification quality and traceability, identify inconsistencies and gaps, and produce evidence-based repository assurance reports.

The plan must be grounded in the actual repository, not in a hypothetical or generic project structure.

The priority is a practical, usable RAA that can subsequently be tested and evaluated against the Guided Payroll Activation documents.

## 2. Implementation environment, the existing Guided Payroll Activation repository

The existing guided-payroll-activation repository is the primary implementation and operating environment. It is a documents-and-diagrams repository for improving bulk guided activation of employee profiles in a payroll management system. It has no application code, build or tests.

The RAA must be designed with awareness of its actual:

- Repository structure.
- Guided payroll activation business context: the problem statement, the three target metrics (65 percent faster activation, 75 percent fewer support touchpoints per 1,000 activations, 99.8 percent first-time-right), the six epics and stories PA-01 to PA-16.
- Business and solution architecture artefacts: BIZ-001 to BIZ-008, ARC-001 to ARC-007, OPS-002, OPS-003, OPS-009 and SOL-001 to SOL-007.
- Specifications: SPEC-001 and the UISpec contract.
- Governance records and approval evidence: GOV-001 (HRD and AUTH records) and the baseline artefacts, none of which is approved.
- Existing engineering instructions: the root CLAUDE.md.
- Existing Claude Code Harness configuration: the Task 08.1 baseline assessment (E81-F-01 to E81-F-31).

Before planning anything, inspect the current repository and establish the actual structure.

Do not invent directories, files, artefacts, relationships or governance requirements.

The four Skills must be reusable for future repository assurance activities while remaining grounded in this payroll-domain implementation. The payroll product, its proposed Google Cloud stack (DEC-022) and the business decisions in BIZ-005 are not part of the RAA. The RAA is tooling for working on the documents. AI in the payroll product only suggests, and people approve. Do not confuse that rule with the RAA design decisions.

## 3. Existing CLAUDE.md, mandatory preservation

The existing root CLAUDE.md is the authoritative project instruction file.

It must remain the foundation for the RAA implementation.

Mandatory requirements:

1. Inspect the existing root CLAUDE.md before planning the Skills.
2. Follow its current instructions, restrictions and governance requirements.
3. Do not create a new CLAUDE.md.
4. Do not replace, rewrite, reorganise or modify the existing CLAUDE.md during Task 08.3.
5. Do not introduce competing project instructions or duplicate governance frameworks.
6. Each planned RAA Skill must reference and follow the applicable requirements in the existing CLAUDE.md. CLAUDE.md has no numbered sections. Cite its section names: "What this repository is", "Source of truth", "Project rules to keep consistent", "Writing style", "Diagrams" and "Git". Record the absence of a harness governance section as a limitation (RAA-D4).
7. Identify any RAA-specific permanent instructions that may eventually be needed, but report them separately as proposals.

Any proposed change to CLAUDE.md follows the HD-06 disposition (HRD-013): the root CLAUDE.md stays the only Rules file and is unchanged, and RAA constraints are stated in the SKILL.md procedures, which cite GOV-001. There is no CLAUDE.md section 8 PCR process in this repository, so report that as a gap and do not invent one.

Task 08.3 does not authorise changes to CLAUDE.md.

## 4. Governing decisions and accepted architecture

Treat the following recorded decisions as binding. They are recorded design decisions in GOV-001, not approved artefacts.

### RAA decisions

- RAA-D1 (HRD-010): the RAA operates within the main Claude Code session as an engineering-time Harness capability. No standalone application or separate agent is introduced.
- RAA-D2 (HRD-010): no exception to CLAUDE.md and no change to it. In particular "What this repository is" (documents and diagrams only, no application code) and "Git" still apply. The guide's "CLAUDE.md section 4" has no equivalent.
- RAA-D3 (HRD-010): RAA procedures use text-only SKILL.md files. No validator scripts, check scripts or dependency installations. Skills are read-only by default.
- RAA-D4 (HRD-010): governance traceability rests on the least-privilege policy (H-01, HRD-002) and the operating-mode policy (H-03, HRD-003), together with the CLAUDE.md rules named in RAA-D2. The guide's "CLAUDE.md sections 8 and 9" have no equivalent.
- RAA-D5 (HRD-010): RAA findings, execution traces and final reports are session-only by default.
- RAA-D6 (HRD-010): the RAA may recommend findings that could warrant a PCR but cannot create, register, approve or change the status of any PCR.

### Harness design decisions

- HD-05 (HRD-012, AUTH-003): the Active-Scope Manifest is deferred. GOV-001 is the single source of authority for scope.
- HD-06 (HRD-013, AUTH-004): the root CLAUDE.md only. No nested CLAUDE.md files and no `.claude/rules/` files. Skill-specific procedures belong in SKILL.md and cite GOV-001. The guide's wording, "root CLAUDE.md is the location for always-on RAA rules", is read within this decision.
- HD-07 (HRD-014, AUTH-005): no Hooks and no supporting scripts for the current RAA scope. HD-07a (scripts) and HD-07b (Hook configuration) are deferred.
- HD-08: no record exists in this repository. RAA-D5 (session-only reports) and the open REPO-001 finding R07-F-04 apply. Persistent evidence requires case-specific authorisation. Report this as a gap.
- HD-11 (HRD-015, AUTH-006): Option B, a project-local Plugin, was selected as the RAA distribution strategy, limited to text-only Skills with no Hooks, MCP servers or scripts. Building it is not authorised. Creating a Plugin, its manifest or any `.claude/` or `.claude-plugin/` file needs a separate HRD and AUTH record that lifts the Plugin exclusion in HRD-010. The guide's statement, "No Plugin is required for the current RAA implementation", does not match this record. Follow HRD-015 and report the difference.

Do not silently change, reinterpret or expand these decisions.

## 5. Initial RAA architecture, four Skills

Plan the following four reusable Skills.

### Skill 1: Repository Inspector

Purpose:

Establish an evidence-based understanding of the actual repository.

Responsibilities:

- Inspect repository structure and relevant files.
- Identify architecture, application, configuration and documentation components. This repository has documents and diagrams only. State where application components are absent rather than assuming them.
- Identify repository entry points and dependencies where supported by evidence, starting with README.md, `requirements-document-map.md` and REPO-001.
- Examine the Guided Payroll Activation domain structure: the epics, the capability map and value stream, the process and exception models, and the solution architecture views.
- Identify relationships between business, architecture, specification and implementation artefacts (BIZ, ARC, OPS, SOL, SPEC).
- Distinguish actual evidence from proposed or documented architecture. The Google Cloud stack in `tech-stack.md` and `docs/solution-architecture.svg` is a proposal (DEC-022).
- Identify missing, unexpected or potentially inconsistent repository components.
- Report relevant Git HEAD and working-tree information using permitted read-only inspection.

Expected output:

A structured repository inspection report containing repository context, components, relationships, evidence, observations and gaps.

### Skill 2: Governance Auditor

Purpose:

Evaluate repository artefacts against the applicable project governance requirements.

Responsibilities:

- Examine the existing CLAUDE.md and the relevant governance records in GOV-001.
- Check evidence of human approvals and implementation authorisations. Record that no source artefact in this repository is approved.
- Examine consistency between recorded decisions, requirements and implementation evidence.
- Identify governance gaps and unresolved decisions, including the open REPO-001 questions, E81-DR items and BIZ-005 decisions.
- Distinguish confirmed evidence, working baselines, assumptions, information gaps and decisions requiring approval.
- Identify potential non-conformance without independently changing governance status.
- Identify whether a proposed action requires additional human authorisation.

Expected output:

A governance assurance assessment containing findings, evidence references, unresolved matters and recommendations.

### Skill 3: Specification Analyst

Purpose:

Evaluate the quality, consistency and traceability of the Guided Payroll Activation specifications.

Responsibilities:

- Examine the relevant business and technical specifications: the backlog and epics, SPEC-001 (124 specifications and the UISpec contract), SOL-001 to SOL-007, and the OPS and ARC artefacts.
- Assess relationships between business intent, requirements, architecture and implementation, using ARC-003 and the capability, story and rule identifiers.
- Identify missing, ambiguous or contradictory requirements.
- Examine specification dependencies and traceability.
- Identify unsupported assumptions and undocumented interfaces, for example the unidentified payroll management system and statutory engine (SOL-001 G-01, G-02).
- Distinguish documented capabilities from implemented or deployed capabilities. No payroll solution is implemented in this repository.
- Identify unresolved specification decisions.
- Examine whether specifications are consistent with the established guided activation context: batch activation, validation and dry run, partial activation with record isolation, remediation, and review. Check that AI is described only as suggesting and people as approving.

Expected output:

A specification quality and traceability assessment.

### Skill 4: Assurance Reporter

Purpose:

Consolidate findings from the other RAA capabilities into a coherent assurance report.

Responsibilities:

- Consolidate repository, governance and specification findings.
- Identify material risks, gaps and inconsistencies.
- Assign transparent severity and confidence classifications.
- Provide evidence-based recommendations and suggested next actions.
- Preserve traceability to the original repository evidence.
- Distinguish factual findings from interpretations, recommendations and decisions requiring human approval.
- Identify areas that could not be assessed because of missing evidence.

Expected output:

A consolidated Repository Assurance Report, returned in the session (RAA-D5).

## 6. Proposed implementation structure

First inspect existing repository conventions and current Claude Code configuration. At the last inspection, the repository had no `.claude/` directory and no project-level Skills, Plugin or settings (E81-F-16, HRD-015). Confirm this and do not assume it.

The guide's structure is, for reference:

```
.claude/
  skills/
    repository-inspector/
      SKILL.md
    governance-auditor/
      SKILL.md
    specification-analyst/
      SKILL.md
    assurance-reporter/
      SKILL.md
```

Use it as the proposed structure only if it is compatible with the existing repository and with HRD-015. HRD-015 selects a project-local Plugin as the distribution strategy, so a Plugin layout may apply instead. Do not choose between the two. Report the compatibility, the conflict and the decision needed.

Adding any `.claude/` or `.claude-plugin/` file to this documents-only repository also depends on REPO-001 question 3 and E81-DR-06, which are open.

Do not overwrite or replace existing files.

If the proposed directory or filenames conflict with existing repository conventions or recorded decisions, stop and report the conflict before proceeding.

Each planned SKILL.md must contain:

1. Skill name and purpose.
2. Invocation conditions.
3. Applicable inputs and evidence.
4. Step-by-step operating procedure.
5. Expected output structure.
6. Evidence and provenance requirements.
7. Safety and governance boundaries.
8. Limitations and conditions requiring human review.
9. References to relevant existing CLAUDE.md requirements, and to the GOV-001 records that state RAA constraints (HRD-010, HRD-012 to HRD-015), which keeps GOV-001 the single authority.

The Skills must not duplicate the entire project governance framework.

## 7. Evidence and assurance standards

Use the established evidence classifications:

- C: Confirmed.
- W: Working baseline.
- A: Assumption.
- G: Information gap.
- D: Decision requiring approval.
- P: Proposed interpretation, as used in the Task 08.1 assessment.

Do not silently promote assumptions, gaps or proposed interpretations into confirmed facts.

Each material finding should include, where available:

1. Finding ID.
2. Finding description.
3. Repository path.
4. Relevant file and line number, or governance record ID.
5. Supporting excerpt or evidence hash.
6. Inspection method.
7. Evidence classification.
8. Confidence classification.
9. Severity classification.
10. Implication.
11. Recommended next action.

Do not invent evidence, line numbers, hashes, approval records or governance decisions.

Preserve the distinction between:

- Evidence status.
- Specification lifecycle. The baseline artefacts here are DRAFT.
- Readiness.
- Human approval.
- Implementation authorisation.

## 8. Read-only operating principles

The RAA must operate as a read-only assurance capability by default. This planning run is read-only throughout.

The four Skills must not autonomously:

- Modify application source code. None exists here.
- Modify existing specifications.
- Modify governance records.
- Change CLAUDE.md.
- Create or register PCRs.
- Approve requirements, specifications or architecture.
- Change governance status.
- Install dependencies.
- Create validator scripts.
- Create Hooks or Hook scripts.
- Install or package Plugins.
- Perform Git staging, committing, reverting, resetting or cleanup.
- Change Claude Code permissions or operating modes.
- Bypass or modify the company-managed controls (the managed hooks from source zscaler-ai-protect, whose effect is unknown, HRD-012 to HRD-014).

In this plan-only run, no repository file is created or changed, including the four SKILL.md files. The four SKILL.md files are the only repository creations that a later, separately authorised implementation would make. Do not interpret this prompt as authorisation to create them, or as permission for unrelated repository changes.

No report or plan is written to the repository (RAA-D5). Return it in the session.

Preserve existing user modifications and untracked files.

## 9. H-01 and H-03 requirements

### H-01: Least privilege (HRD-002)

Respect least-privilege permission boundaries.

The guide reports that a permanent `Bash(python *)` allow rule was removed. This repository has no equivalent record. The Task 08.1 assessment found user-level deny and ask lists whose values were not read (E81-F-10) and no project-level permission settings (E81-F-16). The values and effect remain open (E81-DR-08). Do not represent any of this as proof that permission pathways are technically enforced.

Do not assume a command is authorised simply because it is technically available.

### H-03: Operating mode (HRD-003)

Use Plan mode for inspection and design. A later implementation uses Default (manual) mode with permission prompts, as HRD-003 records, and only after a separate authorisation.

Do not use Auto mode while the documented environment mismatch remains unresolved. The Task 08.1 cloud re-run ran in Auto mode, and a user-level Stop hook that asks for commit and push may be present (E81-F-11, E81-F-28, E81-DR-05).

Do not change Claude Code operating-mode settings.

If the current operating mode cannot be established, stop and report the issue.

## 10. Implementation sequence

Execute in the following order. This run completes Steps 1 and 2, prepares Steps 3 and 4 as a plan, and stops before any write.

### Step 1: Establish the current baseline

Inspect:

- Repository root.
- Existing root CLAUDE.md.
- Existing `.claude/` structure.
- Existing Skills, if any.
- Relevant Guided Payroll Activation architecture and specification artefacts.
- GOV-001. There is no GOV-002. Confirm that, and note that PCRs live in the documents that define them, for example `validation/task-01-completion-record.md` and ARC-007.
- Confirm that GOV-001 holds HRD-002, HRD-003, HRD-010 to HRD-015 and AUTH-002 to AUTH-006. If any is missing, stop and report.
- Current Git HEAD and working-tree status.
- The Claude Code version, and where you ran. Earlier records note CLI 2.1.332 and extension 2.1.335, then 2.1.337 and 2.1.340. Record any difference.

Use read-only inspection.

Preserve all existing work.

### Step 2: Confirm implementation compatibility

Determine:

- Whether the proposed Skills directory is appropriate, given HRD-015 and the open REPO-001 question 3 and E81-DR-06.
- Whether existing Skills or instructions overlap with the proposed capabilities. The Task 08.1 assessment found user and synced Skills that are general purpose (E81-F-17).
- Whether the four Skills can be created without conflicting with existing instructions or recorded decisions.
- Whether the current environment satisfies the applicable operating-mode requirements.
- Which authorisation record would be needed before any write: a separate HRD and AUTH record that covers the four Skills and lifts the relevant exclusions in HRD-010 and HRD-015. State its proposed scope as a proposal and do not create it.

If a material conflict exists, stop and report it.

### Step 3: Plan the four Skills

Do not create any file. Prepare, for each of the four Skills, a planned SKILL.md outline that covers the nine required sections, the repository evidence it would use, the CLAUDE.md and GOV-001 references it would cite, and its boundaries. The files must be text-only, and the plan must not include scripts, configuration changes, Hooks, Plugins, additional agents or other artefacts.

### Step 4: Review the plan

Review the plan against:

- Completeness.
- Consistency.
- Reusability.
- Payroll-domain relevance.
- Evidence traceability.
- Read-only boundaries.
- Consistency with accepted RAA and Harness decisions.
- Compliance with the existing CLAUDE.md.

Correct defects in the plan only.

### Step 5: Report the plan

Provide the report described below, and stop.

## 11. Final implementation plan report

Provide:

A. Plan summary.

B. Exact repository paths proposed for all four Skills, and the layout question under HRD-015.

C. Purpose and functionality of each Skill.

D. How the four Skills work together.

E. How the Skills use the existing CLAUDE.md.

F. How the Skills incorporate the Guided Payroll Activation context.

G. Governance and safety compliance assessment, including every conflict with recorded decisions.

H. Review evidence for the plan of each Skill.

I. Git HEAD and working-tree status, using read-only inspection.

J. Confirmation that no files, settings, permissions or governance records were changed.

K. Remaining limitations and unresolved issues, with the decisions that need a human, and the proposed authorisation record for a later implementation.

L. Recommended practical demonstration for the follow-on evaluation of the RAA (the learning guide's Task 8.4). Base its known-answer cases on conditions that this repository's evidence shows, for example open findings in REPO-001, the Task 08.1 assessment and GOV-001. Do not invent cases.

## 12. Definition of completion

The Task 08.3 planning run is complete when:

- The baseline and the compatibility checks are reported from read-only inspection.
- The plan covers all four intended Skills and the proposed repository location, with the HRD-015 conflict stated.
- The existing root CLAUDE.md, GOV-001 and all other files remain unchanged.
- The plan is grounded in the actual Guided Payroll Activation repository.
- Its instructions are internally consistent.
- It respects accepted RAA and Harness decisions.
- The Skills it describes operate as read-only assurance procedures.
- It defines traceable, evidence-based outputs.
- No repository changes have been made.

Do not claim that the RAA is implemented, validated or production-ready merely because a plan exists.

Task 08.3 implementation, and the later evaluation, need separate authorisation.

## 13. Execution instruction

Begin the Task 08.3 plan in the existing guided-payroll-activation repository, in Plan mode.

Prioritise a working, understandable and reusable RAA over unnecessary infrastructure or additional governance documentation.

Use the existing CLAUDE.md as the project foundation.

Plan only the four text-only Skills. Do not create any file.

Stop and report if a material safety, authorisation or repository conflict prevents the plan.

Do not perform any Git commit or other Git write operation. Do not create an HRD, AUTH or PCR record and do not edit GOV-001.

**Proceed with the Task 08.3 plan within this explicitly defined, read-only scope. No implementation authorisation is granted by this prompt.**
