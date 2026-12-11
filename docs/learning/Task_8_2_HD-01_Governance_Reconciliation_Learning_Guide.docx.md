**HD-01**

# **Governance Reconciliation** **Learning Guide**

Task 8.2 authorization • H-01 • H-03 • Repository Assurance Assistant

*Beginner-friendly explanation, complete Claude Code prompt, reported outcome and learning checks*

| PURPOSEUnderstand how a human decision and a limited authorization are translated into an auditable governance record—without accidentally authorizing implementation. |
| :---- |

# **1\. What is HD-01?**

HD-01 is a governance-reconciliation decision within Task 8\. It asks whether GOV-001 accurately records the earlier Task 8.2 authorization, the accepted H-01 and H-03 design decisions, and the selection of the Repository Assurance Assistant as the practical project.

A decision made in a conversation should not remain only in chat when the project requires an auditable record. It should be captured in the governance register with its scope, evidence, limitations and status.

# **2\. Key terms in plain language**

| Term | Beginner-friendly meaning |
| :---- | :---- |
| **GOV-001** | The decision and baseline log: the central register used here to record governance decisions, approvals and authorizations. |
| **HRD** | Human Review/Decision record. It captures what the human reviewer decided and the relevant rationale or boundaries. |
| **AUTH** | Authorization record. It states exactly what work is permitted and what is excluded. |
| **H-01** | Least-privilege permissions policy: grant only the permissions needed. Design accepted; technical enforcement not verified. |
| **H-03** | Operating-mode policy: Plan for inspection/design; Default with permission prompts for separately authorized implementation/validation; avoid Auto Mode until the environment mismatch is resolved. |
| **Read-only** | The activity may inspect information but must not change project files, settings, dependencies or Git state. |
| **Response-only** | The output is delivered in the conversation/report rather than written into project files. |
| **Retrospective record** | A record added later to document an earlier decision or authorization. It must not invent dates or evidence. |
| **Git status** | A view of changed, staged and untracked files. Nothing staged does not mean the working tree is clean. |
| **SHA-256** | A cryptographic fingerprint of exact file contents. A changed hash indicates changed content, not that the edit is correct. |

# **3\. Why HD-01 was needed**

The existing register already contained HRD-025/AUTH-038 and, according to the completion report, HRD-026/AUTH-039. Therefore the Task 8.2 authorization did not need to be duplicated. The reconciliation added H-01 and H-03 and the new practical-project direction, while pointing to the existing Task 8.2 records.

## **The important distinction**

* A design decision says what policy or direction the project accepts.  
* An authorization says what activity is permitted.  
* A technical verification checks whether the intended control actually works.  
* Accepting H-01 or H-03 does not prove that either control is implemented.  
* Task 8.2 authorization does not automatically authorize Task 8.3.

# **4\. What was reconciled?**

| Item | What the record says | What it does NOT mean |
| :---- | :---- | :---- |
| **A. Task 8.2 authorization** | Already recorded in HRD-026 and AUTH-039 (2026-12-03). HRD-027 points to them and confirms the limited scope: read-only, design-only, response-only. | It does not authorize Task 8.3 or implementation. |
| **B. H-01** | Least-privilege permissions accepted as a design decision. The report says existing permissions were allow-only, with no deny/ask rules. | It does not prove least-privilege enforcement is implemented or verified. |
| **C. H-03** | Plan for inspection/design; Default with prompts for separately authorized implementation/validation; no Auto Mode for governed work until the mismatch is resolved. | It does not mean the environment has been corrected or the session mode independently verified. |
| **D. Practical project** | Repository Assurance Assistant selected to replace the landing-page practical project. Direction only; no design yet. | It does not authorize implementation. Agent SDK work remains in Task 9\. |

# **5\. Repository Assurance Assistant: intended learning project**

The selected practical project is an AI-powered, governed engineering assistant. It inspects a software repository, assesses governance and specification quality, identifies gaps or inconsistencies, and produces an evidence-based assurance report. Its operating principle is read-only inspection, evidence-based analysis and human-controlled decisions.

| Capability | Purpose |
| :---- | :---- |
| **Repository Inspector** | Inspects repository structure and project artefacts. |
| **Governance Auditor** | Checks decisions, approvals, authorizations and evidence references. |
| **Specification Analyst** | Checks completeness, consistency, relationships and traceability. |
| **Gap and Risk Identifier** | Highlights missing information, unresolved decisions and inconsistencies. |
| **Assurance Reporter** | Produces findings, evidence, severity and recommendations for human review. |

# **6\. Complete Claude Code prompt for HD-01**

The prompt below defines the task boundary, pre-checks, records to reconcile, change controls, validation and stop conditions. It is included as a reusable learning example.

\# HD-01 — GOV-001 Governance Reconciliation

 

\#\# Objective

Reconcile the previously granted Task 8.2 authorization and the subsequently accepted H-01 and H-03 design decisions into the existing GOV-001 governance register.

 

This is a narrowly scoped governance-record update. It is NOT authorization to implement Task 8.3.

 

\#\# 1\. Mandatory pre-checks

1\. Operate in Plan mode for inspection and preparation. Do not use Auto Mode.

2\. Inspect the current repository path and confirm that it is the banking customer onboarding project.

3\. Run a fresh, read-only Git status check. Do not stage, commit, discard, stash, reset, or otherwise change Git state.

4\. Locate and read the current GOV-001. Do not assume its path or use an older copy.

5\. Locate and verify the existing HRD-025 and AUTH-038 entries.

6\. Inspect the existing numbering, structure, terminology and conventions for HRD and AUTH entries.

7\. Verify that no newer GOV-001 changes have invalidated the proposed reconciliation.

 

If the repository or evidence cannot be verified, stop and report the issue. Do not guess.

 

\#\# 2\. Records to reconcile

 

\#\#\# A. Task 8.2 authorization

Record the authorization granted in the conversation for Task 8.2 — Harness design and specification work.

 

Capture its actual scope accurately:

\- Read-only inspection and design/specification work.

\- Response-only output.

\- No repository artefact modifications during the authorized Task 8.2 work.

\- No settings changes, dependency installation, implementation or Git operations.

 

Record the authorization as retrospective governance evidence, with a clear reference to its conversational origin. Do not represent it as an authorization for Task 8.3.

 

\#\#\# B. H-01 — Least-privilege permission policy

Record the accepted design decision:

\- Least-privilege permissions are the governing design direction.

\- Technical enforcement and verification remain pending.

\- Acceptance of the design does not establish that the policy is already technically enforced.

 

\#\#\# C. H-03 — Operating-mode policy

Record the accepted design decision:

\- Plan mode: inspection and design.

\- Default mode with permission prompts: separately authorized implementation and validation.

\- Auto Mode: not to be used for governed work until the environment mismatch is resolved.

 

Clearly state that the design is accepted but actual environment correction and technical verification remain pending.

 

\#\#\# D. Practical project direction

Record that the Repository Assurance Assistant has been selected as the practical project direction for the Task 8 programme.

 

Its intended scope is repository inspection, governance auditing, specification and traceability analysis, gap identification, and evidence-based assurance reporting.

 

This is a project-direction decision only. It does not authorize implementation.

 

\#\# 3\. Change-control requirements

1\. Preserve HRD-025 and AUTH-038 unchanged.

2\. Create new HRD and AUTH entries using the next valid identifiers, determined by inspecting GOV-001.

3\. Maintain the existing register format and governance conventions.

4\. Include the decision date, reviewer/source, scope, limitations, status and cross-references where supported by evidence.

5\. Do not invent dates, identifiers, approvals, evidence or authorization details.

6\. Do not change any other file.

7\. Do not modify CLAUDE.md, permissions, hooks, skills, plugins, settings, schemas, validators or application code.

8\. Do not perform Git write or remote operations.

 

\#\# 4\. Validation

After the GOV-001 update:

\- Confirm the new entries are present and correctly cross-referenced.

\- Confirm HRD-025 and AUTH-038 remain unchanged.

\- Confirm the new records do not imply technical verification of H-01 or H-03.

\- Confirm no Task 8.3 implementation authorization has been granted.

\- Inspect the final diff and confirm that GOV-001 is the only modified file.

 

\#\# 5\. Required completion report

Return a concise report containing:

1\. GOV-001 file path.

2\. New HRD and AUTH identifiers.

3\. Summary of each recorded decision.

4\. Evidence and source references used.

5\. Validation results.

6\. Final Git status.

7\. Any unresolved issues.

 

Stop condition: If the existing evidence does not support a proposed entry, do not insert it. Report the gap for human review instead.

 

Success criterion: GOV-001 contains an accurate, traceable reconciliation of Task 8.2 authorization, H-01 and H-03, while preserving the boundary that Task 8.3 remains unauthorized.

# **7\. Understanding the completion report**

The supplied Claude Code report says the update was recorded as HRD-027 and AUTH-040. It says the Task 8.2 authorization was already recorded in HRD-026 and AUTH-039, so no duplicate authorization record was created. This demonstrates why the agent must inspect the current register before choosing identifiers.

| Report field | Reported result |
| :---- | :---- |
| **File** | docs/governance/GOV-001-decision-and-baseline-log.yaml |
| **SHA-256 before** | b4d7f6f0…2ccc (abbreviated in the supplied report) |
| **SHA-256 after** | af8cf84b074261914602c0b51c7e2b76254b91d230cf61e1b15e789b6d9051a5 |
| **New records** | HRD-027 and AUTH-040 |
| **Existing Task 8.2 records** | HRD-026 and AUTH-039; reported unchanged |
| **Validation** | YAML parses; no duplicate IDs; HRD-027 and AUTH-040 cross-reference each other. |
| **Git state** | GOV-001 and GOV-002 reported modified; several paths reported untracked; nothing staged or committed. |
| **Task 8.3** | Still not authorized. |

# **8\. Read the Git status correctly**

The report says GOV-001 and GOV-002 are modified, several paths are untracked, and nothing is staged or committed. These statements can all be true at the same time.

* Modified: a tracked file differs from its last committed version.  
* Untracked: Git sees a file or directory that is not yet tracked.  
* Staged: a change has been added to the Git index and is prepared for a commit.  
* Committed: a snapshot has been saved in Git history.

Therefore, 'nothing staged or committed' does not mean 'only one file is modified' or 'the working tree is clean'. The report explicitly says GOV-002 was already modified before this HD-01 update.

# **9\. What is closed and what remains open?**

| Area | Status in supplied report | Meaning |
| :---- | :---- | :---- |
| **HD-01** | Reported as completed | The reported GOV-001 update captures the authorization references, H-01, H-03 and project direction. |
| **H-01/H-03 technical verification** | Pending | Accepted design is not proof of technical enforcement or environment correction. |
| **Task 8.3** | Not authorized | A separate explicit scope and authorization are required. |
| **HD-02 to HD-16** | Open | Further decisions remain. |
| **Landing-page items** | Need reassessment | HD-03, 04, 09, 10, 15 and SK-LP-01 to 07 need reconsideration after the project change. |
| **Task 6 unresolved decisions** | Remain open | The listed D-T6, J and T6-OI items are not resolved by HD-01. |
| **PCR-035 / repository references** | Open | The report says PCR-035 remains open and REP-001/002 do not list Task 8.1 and 8.2 files. |
| **CLAUDE.md** | Sections 3, 11 and 12 out of date | These updates remain open. |
| **Git commit decision** | Open | No commit has been made; a separate decision is needed. |

# **10\. Key learning points**

* **Inspect before adding records.** Read the current register and identify the next valid IDs. This prevents duplicates and invented identifiers.  
* **Reuse existing evidence.** Task 8.2 authorization was already recorded in HRD-026/AUTH-039, so HRD-027 points to them.  
* **Record boundaries.** A good authorization states what is allowed and what is excluded.  
* **Separate acceptance from implementation.** H-01 and H-03 are accepted designs; verification remains pending.  
* **Separate direction from permission.** Choosing the Repository Assurance Assistant does not authorize building it.  
* **Validate the result.** Syntax, unique IDs, cross-references, diff inspection and Git status checks provide different assurance.  
* **Report limitations honestly.** The supplied report says earlier uncommitted entries could not be compared with Git history.

# **11\. Knowledge check**

1. What is the difference between an HRD record and an AUTH record?  
2. Why was no new Task 8.2 authorization entry needed in HRD-027?  
3. Does accepting H-01 prove least-privilege permissions are technically enforced?  
4. What is the H-03 operating-mode direction?  
5. Does selecting the Repository Assurance Assistant authorize Task 8.3 implementation?  
6. Can a repository have modified files and still have nothing staged or committed?  
7. What does a SHA-256 hash tell us, and what does it not prove?

## **Suggested answers**

**1\.** HRD records the human decision/review; AUTH records the permitted scope of work.

**2\.** The report says HRD-026 and AUTH-039 already recorded it, so HRD-027 references them.

**3\.** No. Acceptance records the intended design; technical verification must establish whether it is enforced.

**4\.** Plan for inspection/design; Default with permission prompts for separately authorized implementation/validation; avoid Auto Mode until the mismatch is resolved.

**5\.** No. Project direction is not implementation authorization.

**6\.** Yes. Modified files can remain unstaged and uncommitted.

**7\.** It fingerprints exact file content; it does not prove the content is correct, authorized or safe.

# **12\. Checklist for future governance updates**

☐ Confirm the correct repository and current file path.

☐ Use the approved operating mode.

☐ Inspect the current governance register and existing related records.

☐ Identify the exact decision or authorization being recorded.

☐ State scope, exclusions, evidence, source and status.

☐ Use the next valid identifier; do not guess.

☐ Make only the explicitly authorized file changes.

☐ Validate syntax, identifiers, cross-references and the diff.

☐ Check modified, untracked, staged and committed states separately.

☐ State what remains unresolved and what is still unauthorized.

# **13\. Final takeaway**

HD-01 demonstrates a core principle of governed AI-native engineering: an assistant may help maintain the governance record, but it must preserve the exact boundaries of human decisions. A recorded design direction is not an implemented control, and a project choice is not permission to build. The reported outcome keeps Task 8.3 unauthorized and leaves the remaining decisions visible for explicit human review.

**Evidence note:** This guide is based on the HD-01 prompt and the Claude Code completion report supplied in the conversation. Repository changes and validation results are presented as reported by Claude Code; they have not been independently re-inspected during document creation.