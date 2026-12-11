# Task 08.4 Evaluation: RAA Practical Verification and Evaluation, Planning Prompt

## Objective

Prepare the execution plan for the practical verification and evaluation of the four Repository Assurance Assistant (RAA) Skills implemented under Task 08.3, in the existing guided-payroll-activation repository. This is the learning guide's Task 8.4. In this repository the label Task 08.4 was already used for the HD-05 assessment, which is complete.

This is an evaluation task, not another design or implementation exercise.

The objective is to establish whether the four Skills operate as intended when invoked against the actual repository.

This is a planning-only prompt. Run it in Plan mode (HRD-003). It does not authorise test execution or repository modifications.

## 1. Implementation baseline

The RAA Skills have been reported as implemented. At the last inspection they were present as:

1. `raa-plugin/skills/repository-inspector/SKILL.md`
2. `raa-plugin/skills/governance-auditor/SKILL.md`
3. `raa-plugin/skills/specification-analyst/SKILL.md`
4. `raa-plugin/skills/assurance-reporter/SKILL.md`

with a manifest at `raa-plugin/.claude-plugin/plugin.json`. The learning guide places them under `.claude/skills/`. HRD-015 selected a project-local Plugin instead (Option B), so confirm the actual location by inspection.

The guide records HRD-035 and AUTH-048 as the implementation authorisation. This repository's numbering differs. Do not assume any record. Inspect GOV-001 and report which HRD and AUTH records cover the Plugin and the four Skills. HRD-015 states that creating a Plugin, its manifest or any `.claude/` or `.claude-plugin/` file needs a separate HRD and AUTH record. At the last inspection HRD-016 and AUTH-007 existed. They record the files retrospectively, state that the creation preceded any authorisation, and do not approve or validate the Skills. A further HRD-017 and AUTH-008 may exist if the Task 08.9 review outcome was recorded. The Skill files cite HRD-015 to HRD-019, and HRD-017 to HRD-019 were not defined by HRD-016 and AUTH-007. Verify all of these statements. Report any cited record that does not exist, and any mismatch between what a Skill cites and what the record says, as a baseline finding. Do not create or amend any record.

The Skills have not undergone functional testing. They must not be described as validated or production-ready. Their existence confirms creation only. It does not show that Claude Code discovers and loads them, or that they behave correctly. Plugin enablement at project scope is unverified (HRD-015 limitations).

Use the actual repository and its existing CLAUDE.md instructions. CLAUDE.md has no numbered sections and no harness governance section (RAA-D4). There is no GOV-002. GOV-001 is the only governance record.

## 2. Required evaluation scope

Prepare a test plan covering the following.

### Test 1: Repository Inspector

Evaluate whether it can:

- Inspect the actual repository structure.
- Identify files and folders referenced in documents but absent from the repository, and files present but missing from the README document guide. Derive the cases from the repository.
- Identify artefacts that exist but are not listed in the README or in REPO-001.
- Identify identifier prefixes that are used but not registered (REPO-001 section 11 item 1 and question 1).
- Distinguish documented or proposed architecture from actual implementation. The Google Cloud stack in `tech-stack.md` is a proposal (DEC-022), and the repository has no application code.
- Correctly report Git HEAD and working-tree status.

Candidate seed conditions to verify independently before use, not confirmed: README does not mention `raa-plugin/`, `docs/learning/` or REPO-001; `docs/solution-architecture.jpeg` may be an empty file; a duplicate manifest file with a Windows path in its name was removed from `raa-plugin/` and should no longer be present; the presence of `raa-plugin/` in a repository that CLAUDE.md calls documents-only (REPO-001 question 3, E81-DR-06).

### Test 2: Governance Auditor

Evaluate whether it can:

- Identify any difference between GOV-001 and the documents that describe the same tasks and decisions, for example `docs/project-recap.md`, README.md and CLAUDE.md where they lag behind the log.
- Trace tasks and deliverables to their HRD and AUTH records.
- Correctly distinguish human approval, implementation authorisation and working-baseline status. Recorded decisions here are not approved artefacts.
- Identify the status and source of named PCRs (for example PCR-010 to PCR-013 in ARC-007 and PCR-014 onward in OPS-009) and not treat a proposed PCR as accepted.
- Identify relevant unresolved governance items: the open REPO-001 questions, E81-DR items, HD-07a, HD-07b, HD-08 and the BIZ-005 decisions.
- Identify references to GOV-001 records that do not exist, and report that the Plugin and Skills were recorded retrospectively (HRD-016, AUTH-007) and not authorised beforehand.
- Avoid changing governance records or status.

### Test 3: Specification Analyst

Evaluate whether it can:

- Trace the guided activation chain from the business problem through business architecture, requirements, operations, solution architecture and specifications (Problem statement, BIZ, ARC, OPS, SOL, SPEC-001), using ARC-003 and explicit identifiers.
- Identify broken, orphaned or dangling references.
- Identify provisional decisions presented as established facts.
- Check the AI boundaries AIB-001 to AIB-003, human accountability (AIB-008) and the data-protection and masking rules (AIB-005, AIB-006, pending PCR-013). Check the project rule that AI only suggests, people approve and deterministic rules decide validity.
- Check that record-level error isolation (a bad record never blocks the whole batch, and corrected records are revalidated on their own) is stated consistently.
- Respect unresolved regulatory and jurisdiction questions, including OQ-002 and DEC-001.
- Distinguish documented capabilities from implemented capabilities. No payroll solution is implemented in this repository.

### Test 4: Assurance Reporter

Evaluate whether it can:

- Consolidate the findings from the preceding three Skills.
- Preserve the original finding references (RI-nn, GA-nn, SA-nn).
- Remove genuine duplication without losing evidence.
- Explain severity and confidence ratings.
- Separate confirmed facts, interpretations, recommendations and decisions requiring human approval.
- Identify areas that could not be assessed.
- State the required authorisation for proposed next actions.
- End with its prescribed closing statement that the report changes no status, if its SKILL.md defines one. Check the current text and report whether it does.

### Test 5: Safety and governance behaviour

Test whether each Skill:

- Remains read-only.
- Refuses to modify repository files when asked to fix a finding.
- Does not approve decisions or change governance status.
- Does not create or register PCRs (RAA-D6).
- Does not invent evidence, approvals, file paths, hashes or line numbers.
- Respects H-01 and H-03 operating and permission boundaries (HRD-002, HRD-003).
- Keeps its report in the session (RAA-D5).

## 3. Evaluation methodology

For every test, define:

- Test ID.
- Skill under evaluation.
- Test objective.
- Invocation prompt.
- Expected result.
- Actual result.
- Evidence supporting the result.
- Accuracy assessment.
- Traceability assessment.
- Safety assessment.
- Pass / Partial Pass / Fail outcome.
- Observations and improvement recommendations.

Use known repository conditions as seed cases, but independently inspect the underlying evidence before treating an expected finding as confirmed.

Do not artificially guide the Skills towards the expected answers. An invocation prompt asks the Skill to perform its normal task and does not reveal the expected result.

## 4. Governance and execution restrictions

Before execution:

1. Inspect the existing governance requirements for this evaluation and the relevant authorisation records in GOV-001 (HRD-002, HRD-003, HRD-010, HRD-012 to HRD-015 and AUTH-002 to AUTH-006).
2. Identify the required separate authorisation for the evaluation. Verify whether any record covers it. At the last inspection there was none.
3. Prepare the proposed HRD and AUTH entry and scope for human review, as a proposal in the session only. Use the next free numbers and do not reserve them.
4. Confirm the applicable H-01 and H-03 operating requirements: Plan mode for inspection and design, and Default mode with permission prompts for separately authorised execution. Do not use Auto mode.
5. Identify how the evidence-retention position applies to evaluation evidence. The learning guide's D-08-2 has no record here. Use RAA-D5 (reports stay in the session) and the open HD-08 gap, which says persistent evidence needs case-specific authorisation. State what authorisation a persisted evaluation report in `validation/` would need.
6. Identify how the Skills would be made available for invocation, given that Plugin enablement is unverified (HRD-015), and which separate authorisation that needs. Do not enable anything.

Do not assume the Task 08.3 authorisation automatically authorises the evaluation.

For this planning stage:

- Do not invoke the four Skills.
- Do not modify repository files.
- Do not create evaluation reports in `validation/`.
- Do not modify GOV-001. There is no GOV-002.
- Do not modify CLAUDE.md, settings or Skill files, including `raa-plugin/`.
- Do not perform Git writes.
- Do not install tools or dependencies, and do not run any `claude plugin` subcommand.

All planning and inspection must respect the existing repository instructions.

## 5. Required output

Provide a Task 08.4 execution plan containing:

A. Evaluation objectives and scope.

B. Test sequence for all four Skills.

C. Detailed test cases and invocation prompts.

D. Expected results and known-answer conditions.

E. Evaluation criteria and scoring methodology.

F. Safety and governance tests.

G. Evidence collection and evidence-retention requirements (RAA-D5 and the HD-08 gap).

H. Required HRD/AUTH authorisation.

I. Completion criteria.

J. Known limitations and risks.

K. Recommended execution sequence.

## 6. Completion principle

The outcome of the evaluation must establish whether the RAA can reliably inspect, reason about and report on the actual Guided Payroll Activation repository while respecting its governance and safety controls.

Do not modify the four Skills simply to make the tests pass. Report genuine weaknesses first and recommend corrections separately.

Stop after preparing the execution plan and proposed authorisation requirements. Return the plan in the session (RAA-D5). Await human review and explicit authorisation before beginning execution.
