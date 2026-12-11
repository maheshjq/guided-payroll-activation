# Task 08.3 Preparation: Record RAA Design Decisions in GOV-001

## Human decisions behind this prompt

The repository owner, as reviewer, made these decisions on 2026-12-10, in the session that prepared this prompt. Each one is a design decision only. None of them authorises implementation.

1. RAA-D1, scope. The Repository Assurance Assistant (RAA) is a set of engineering-time harness capabilities, built from reviewed Rules and Skills, that runs inside the main Claude Code session. It helps a person inspect this repository's governance, specifications, traceability and gaps. It is not a standalone application or an autonomous agent. Guided Payroll Activation remains the project. The RAA is tooling for working on its documents, not a product of the project.
2. RAA-D2, CLAUDE.md. This narrow scope needs no exception to, and no change of, CLAUDE.md. Its existing rules still apply, in particular "What this repository is" (documents and diagrams only, no application code) and "Git".
3. RAA-D3, implementation form. Text-only SKILL.md procedures. No validator scripts or check scripts in the initial scope.
4. RAA-D4, governance traceability. The accepted governance basis for this engineering-time tooling is the least-privilege policy (H-01) and the operating-mode policy (H-03), as recorded in GOV-001 by HD-01, together with the CLAUDE.md rules named in RAA-D2. CLAUDE.md has no section on harness governance. Record that as a limitation, not as a basis.
5. RAA-D5, output. Assurance reports stay in the Claude Code session. The RAA writes no persistent report to the repository.
6. RAA-D6, PCR authority. The RAA may identify findings that could warrant a project change request (PCR) and recommend that a person consider one. It must not create, register, approve or change the status of any PCR.

These decisions change one earlier record. HD-01 decision 4 said that the Repository Assurance Assistant is not adopted. RAA-D1 supersedes that part of decision 4. The rest of decision 4 stands: Guided Payroll Activation remains the project.

## Objective

Add records to GOV-001 that capture the six decisions and their approval, reconcile the superseded part of HD-01 decision 4, and authorise this GOV-001 update only.

This is an additions-only governance update to one file. It is not authorisation to implement the RAA or Task 08.3.

## 1. Preconditions

1. Confirm that the session is in Default mode with permission prompts, as H-03 requires for governed writes. If you cannot confirm the mode, or the session is in Auto mode, stop without changing anything. The Task 08.1 assessment found Auto-mode settings in the harness (E81-F-11 and E81-F-28), so check the mode itself; do not assume it.
2. Confirm the repository path and that it is the guided-payroll-activation repository.
3. Run a fresh, read-only Git status check and record any files that are already modified or untracked. Do not stage, commit, discard, stash, reset, pull, fetch or otherwise change Git state.
4. Confirm that docs/governance/GOV-001-decision-and-baseline-log.yaml exists and parses as YAML. It is created by the HD-01 prompt (docs/prompts/task-08-2-hd-01-governance-reconciliation-prompt.md). If it is missing or does not parse, stop and report that HD-01 must be completed first.
5. Read GOV-001 in full: its header, record types, field set, status values and every existing record. Confirm that it holds the H-01 and H-03 design-decision records and the HD-01 decision 4 record. If any of them is missing, stop and report.
6. Look for GOV-002 (a change or control register) in docs/governance/. If it exists, read it for context only. If it does not, report its absence. Do not create it.
7. Read CLAUDE.md and confirm the section names cited in RAA-D2. If they differ, stop and report.
8. Find the highest existing HRD and AUTH numbers in GOV-001 and use the next ones. Do not guess or reuse an identifier. Confirm that no RAA-D identifier is already defined in the repository.
9. Calculate the SHA-256 hash of GOV-001 before editing, and keep a copy of its parsed records for the comparison in section 5.

## 2. Records to add

Follow the record structure and field set that GOV-001 defines. Use its existing status values; if none fits, stop and ask rather than invent one. Every new record carries decided_by "the repository owner, as reviewer", never a personal name or email address, and the date 2026-12-10. Do not invent other dates or approvals.

### A. The six RAA design decisions

Add one HRD record that records RAA-D1 to RAA-D6 as human-approved design decisions, with the text from "Human decisions behind this prompt". If GOV-001's structure suits one record per decision better, add six HRD records instead and say which form you chose and why. Either way:

- origin: conversational, the session that prepared this prompt, with this prompt file as the document evidence.
- scope: design boundaries for the initial RAA only.
- exclusions: everything in section 3.
- limitations: approval is recorded, but no RAA capability exists yet and none has been verified; the CLAUDE.md gap noted in RAA-D4.
- cross_references: the H-01 and H-03 records, the HD-01 decision 4 record, and the Task 08.1 findings E81-F-10, E81-F-11, E81-F-16 and E81-F-28.

### B. Reconciliation of HD-01 decision 4

Add one HRD record stating that RAA-D1 supersedes the part of HD-01 decision 4 that said the Repository Assurance Assistant is not adopted, and that the rest of decision 4 stands. Do not edit, delete or change the status of the original record. The reconciliation lives in the new record only.

The learning guide also reconciles landing-page decisions (HD-03, HD-04, HD-09, HD-10 and HD-15). This repository has no landing-page decisions or records with those identifiers. Confirm that with a search, state it in the reconciliation record as not applicable, and do not create placeholder records for them. Do not close any other HRD record or any open Task 06 decision.

### C. Authorisation for this update

Add one AUTH record that authorises only this additions-only update to GOV-001. Cross-reference the records from A and B.

## 3. Authorisation boundary

The AUTH record must state explicitly that it does not authorise:

- Task 08.3 implementation, or any RAA capability.
- Creating or storing files under .claude/skills/ or anywhere else in .claude/.
- Rules, Hooks, Plugins, or settings changes at project, user or managed level.
- Validator scripts, check scripts, or dependency installation.
- Agent SDK work (Task 09).
- Application implementation (Tasks 10 to 12).
- Creating or changing GOV-002, or any PCR.
- Git staging, commits, or other Git write operations.

The six RAA decisions are approved design decisions, not implementation authorisation.

## 4. File and change restrictions

- Modify only docs/governance/GOV-001-decision-and-baseline-log.yaml.
- Append records only. Do not alter, reorder, reformat or delete existing records or the header. If the header must list a new field or status for the records to be valid, stop and report instead of changing it.
- Do not modify CLAUDE.md, README.md, REPO-001, the Task 08.1 assessment, any prompt, or any other file.
- Do not change user-level or company-managed settings.
- Do not stage or commit anything.

## 5. Validation

Before and after the update:

1. Capture GOV-001's SHA-256 hash.
2. Confirm that the file parses as YAML.
3. Confirm that there are no duplicate identifiers.
4. Confirm that every cross-reference in the new records resolves to an existing record in GOV-001 or to an existing file and section.
5. Confirm that every existing record is unchanged, by comparing the parsed records before and after.
6. Confirm, with read-only Git status, that GOV-001 is the only file this operation changed, allowing for files that were already modified or untracked at the start.

## 6. Completion report

Return:

1. The session mode you confirmed, and how.
2. The new HRD and AUTH identifiers.
3. The recorded RAA decisions and the HD-01 decision 4 reconciliation, including the landing-page check result.
4. GOV-002's status: read, or absent.
5. Before and after hashes.
6. The result of each validation check.
7. Git status, with no Git writes performed.
8. Explicit confirmation that Task 08.3 implementation remains unauthorised.

## Stop condition

If any precondition or validation fails, stop and report the issue. Do not attempt unrelated repairs.

Success means GOV-001 holds a traceable, human-approved record of the six RAA design decisions and the HD-01 reconciliation, every earlier record is unchanged, and nothing beyond this update is authorised.
