# HD-01: GOV-001 Governance Reconciliation

## Human decisions behind this prompt

The repository owner, as reviewer, made these decisions on 2026-12-10, in the session that prepared this prompt:

1. Create a governance register at docs/governance/GOV-001-decision-and-baseline-log.yaml. The repository has none today (REPO-001 section 9; Task 08.1 assessment, finding E81-F-25 and review question 5).
2. Accept the least-privilege permission policy (the Task 8 learning guide's H-01) as a design decision. Technical enforcement and verification remain pending.
3. Accept the operating-mode policy (the learning guide's H-03) as a design decision: Plan mode for inspection and design; Default mode with permission prompts for separately authorised implementation and validation; no Auto mode for governed work until the environment mismatch is resolved. Environment correction and technical verification remain pending.
4. Record no practical-project direction. Guided Payroll Activation remains the project; the learning guide's Repository Assurance Assistant is not adopted.

## Objective

Create GOV-001 and record in it, accurately and traceably: the Task 08.1 authorisation, the two accepted design decisions above, and the human decisions and acceptances already recorded across the repository's documents.

This is a narrowly scoped governance-record task. It is not authorisation to implement Task 08.2, Task 08.3, any harness control, or any later task.

## 1. Mandatory pre-checks

1. Inspect and prepare in Plan mode. Do not use Auto mode. Write nothing in Plan mode.
2. Confirm the repository path and that it is the guided-payroll-activation repository (Guided Payroll Activation).
3. Run a fresh, read-only Git status check. Do not stage, commit, discard, stash, reset, pull, fetch or otherwise change Git state. Record any files that are already modified or untracked before you start.
4. Confirm that docs/governance/ and GOV-001 do not already exist. If either exists, stop and report: this prompt creates a register; it does not overwrite one.
5. Read CLAUDE.md, README.md, docs/business/README.md (status model and identifier rules), REPO-001 (sections 9 to 14), the Task 08.1 assessment (docs/harness/task-08-1-engineering-harness-baseline-assessment.md, deliverables 8 to 10 and the review questions) and the Task 08.1 prompt (docs/prompts/task-08-1-engineering-harness-baseline-prompt.md, its authorisation block).
6. Confirm that no record with the prefix HRD or AUTH is defined anywhere in the repository. Mentions that cite the learning guides' banking identifiers and state that they do not exist here (for example AUTH-029 in SOL-007, and AUTH-031, AUTH-032, HRD-018 and HRD-019 in the Task 06 prompt) are not records and are not a collision; list them in the completion report. If a real HRD or AUTH record exists, stop and report the collision.
7. Read the source of every retrospective record in section 2E before including it.

When the pre-checks pass, present the complete proposed GOV-001 content for human review. Only after the reviewer approves it, switch to Default mode with permission prompts, and write the one file. If the repository or evidence cannot be verified, stop and report. Do not guess.

## 2. Records to reconcile

Use two record types, defined in the GOV-001 header:

- HRD: a human review or decision record. It captures what the reviewer decided and the boundaries of that decision.
- AUTH: an authorisation record. It states exactly what work was permitted and what was excluded.

Number each type from 001, in the order below. Every record must carry: id, type, title, date (only where a source states it), decided_by ("the repository owner, as reviewer", unless a source names a different role; never a personal name or email address), origin (conversational, document, or both), evidence (exact file paths and sections), scope, exclusions, limitations, status, and cross_references.

### A. Task 08.1 authorisation

Record the authorisation given for Task 08.1, Engineering Harness Baseline Assessment and Architecture Planning, as an AUTH record with a paired HRD record.

Capture its actual scope from the authorisation block of the Task 08.1 prompt:

- Read-only inspection of the repository and the accessible engineering environment.
- Response-only analysis and proposals.
- No file creation or change, no scratch files, no installs, no settings or permission changes, no hooks or plugins run, no Git write or remote operations.
- No Task 08.2 or Task 09 activity.

Record it as retrospective evidence, with its conversational origin. Record separately, as part of the HRD record, the reviewer's later decisions to save the reports: the cloud re-run was saved at the reviewer's request, merged into claude/magical-mayer-itgbof and made the Task 08.1 assessment at docs/harness/task-08-1-engineering-harness-baseline-assessment.md, with the earlier local-run version kept in Git history at commit 4d8a136. The assessment itself remains DRAFT, submitted for review, not accepted. Do not represent this authorisation as covering any later task.

### B. Least-privilege permission policy (learning guide H-01)

Record the accepted design decision as an HRD record:

- Least-privilege permissions are the governing design direction.
- Technical enforcement and verification remain pending.
- Acceptance of the design does not establish that the policy is enforced. The Task 08.1 assessment found user-level deny and ask lists whose values were not read (E81-F-10) and no project-level permission settings (E81-F-16).

Cross-reference the Task 08.1 decision E81-DR-01, and record that this decision answers its design question but not its technical verification (E81-DR-08).

### C. Operating-mode policy (learning guide H-03)

Record the accepted design decision as an HRD record:

- Plan mode: inspection and design.
- Default mode with permission prompts: separately authorised implementation and validation.
- Auto mode: not to be used for governed work until the environment mismatch is resolved.

State clearly that the design is accepted but environment correction and technical verification remain pending. Record the known mismatch: the Task 08.1 cloud re-run ran in Auto mode, and the environment has a Stop hook that asks for commit and push (E81-F-11) and a CLAUDE.md push rule (E81-F-28). Cross-reference E81-DR-02 and E81-DR-05.

### D. Register creation and practical-project direction

Record, as an HRD record, the decision to create GOV-001 at its path, and that no practical-project direction is adopted (decision 4 above). Record that the identifier prefixes HRD and AUTH are introduced by GOV-001, while a repository-wide prefix registry remains an open decision (Task 06 handover item 1; REPO-001 question 1).

### E. Retrospective records of decisions already in the documents

For each of the following, create a retrospective HRD record that points to its source, restates only what the source says, and cites the source's own date if it gives one. Each addresses, in part, the finding that decisions exist only in AI-authored documents (R07-F-05). Record that limitation on each.

1. DEC-022, the technology stack is a proposal, not a constraint: BIZ-005 (status DECIDED, decided_on and decision_source fields) and SOL-005 section 2.4.
2. The Task 04.5 review decisions: SOL-005 section 2.4 (PCR-006 accepted; LBB-06 produces IC-08; IC-06 also arrives through I-4; AD-02 used as a working assumption, not decided).
3. Acceptance of SOL-007 as a working draft for progression: the SOL-007 document control block.
4. The authorisation to proceed with Task 06 without Task 04.7 and to write SPEC-001: the SPEC-001 document control block.
5. Acceptance of REPO-001 as the working reconnaissance baseline for Task 08.1: the REPO-001 document control block.

If a source does not support a record, do not insert it. Report the gap.

## 3. Change-control requirements

1. Create exactly one new file: docs/governance/GOV-001-decision-and-baseline-log.yaml, in a new docs/governance/ folder.
2. Follow the repository's YAML conventions (for example BIZ-005 and OPS-009): a header comment stating DRAFT status, then artifact_id, title, status, version (0.1), sources, a definition of the HRD and AUTH record types, and the records.
3. Set the register status to DRAFT. A record may say a decision was made; it must not mark any artifact as APPROVED.
4. Do not invent dates, identifiers, approvals, evidence, names or authorisation details.
5. Do not change any other file, including CLAUDE.md, README.md, BIZ-005, REPO-001 or the Task 08.1 assessment, even where they are out of date. Report such items instead.
6. Do not modify permissions, hooks, skills, plugins, settings, schemas or validators, and write no code.
7. Do not perform Git write or remote operations. Committing is a separate decision.

## 4. Validation

After writing GOV-001:

- Parse it with an available YAML parser. If none is available without installing anything, say so and do not install one.
- Confirm that every id is unique and follows HRD-NNN or AUTH-NNN.
- Confirm that every cross-reference resolves: each file path exists, and each identifier cited (DEC, PCR, AD, LBB, IC, I, E81, R07) appears in its source document.
- Confirm that the HRD records for the two policies state that technical verification is pending, and that no record implies a control is enforced.
- Confirm that no record authorises Task 08.2, Task 08.3, Task 09 or any implementation.
- Confirm that no personal name or email address appears.
- Inspect git status and confirm that GOV-001 (with its folder) is the only new or changed path compared with the pre-check state.

## 5. Required completion report

Return a concise report containing:

1. The GOV-001 file path.
2. The new HRD and AUTH identifiers, with a one-line title each.
3. A summary of each recorded decision and authorisation.
4. The evidence and source references used.
5. Any proposed record left out because its source did not support it.
6. Validation results, stating which checks were run by a tool and which by reading.
7. The final git status, distinguishing modified, untracked, staged and committed states.
8. Unresolved issues, including the items that are now out of date (for example the CLAUDE.md push rule and its sources list, README.md, and the absence of GOV-001 from REPO-001's maps).

Follow the repository writing style: professional, concise, active voice, no emojis, no bold or italics.

Stop condition: if the existing evidence does not support a proposed record, do not insert it. Report the gap for human review instead.

Success criterion: GOV-001 exists as a draft register containing an accurate, traceable record of the Task 08.1 authorisation, the accepted least-privilege and operating-mode design decisions, and the decisions already recorded in the documents, while preserving that technical verification is pending and that no later task is authorised.
