**TASK 8 — HD-05**

# **Active-Scope Manifest** **Necessity Assessment**

*Beginner-Friendly Learning & Execution Guide*

Purpose: understand what an Active-Scope Manifest is, why its necessity must be assessed, how to run a safe read-only assessment in Claude Code, and how to interpret the resulting report.

# **1\. What are we trying to decide?**

The proposed Active-Scope Manifest is a file that could describe the boundaries of a particular authorized task. The proposed location is:

**.claude/harness/active-scope.yaml**

For example, such a file might declare which task is active, which authorization record applies, which repository paths are in scope, and which types of operations are permitted. These are possible contents to assess—not an instruction to create the file.

HD-05 asks a simple but important question: does RAA need this extra file, or can the existing Claude Code permission controls and human authorization records provide adequate protection?

# **2\. Understand the Repository Assurance Assistant (RAA)**

The approved RAA design decisions are recorded in GOV-001 under HRD-029. In plain language, RAA is intended to help review a repository and report assurance findings. It is not intended to make changes automatically.

* RAA operates as engineering-time Harness capabilities within the main Claude Code session.  
* RAA uses reviewed Rules and text-only Skills.  
* RAA is read-only by default.  
* RAA does not autonomously correct repository defects.  
* Assurance reports are session-only.  
* RAA may recommend that findings be considered for PCR, but cannot create, register, approve or change PCR status.  
* No standalone application or Agent SDK implementation is included.

# **3\. Key concepts in beginner-friendly language**

**Permission controls:** Claude Code controls that determine which actions can run, which require approval, and which are denied.

**Human authorization record:** The governance record that states what a person has explicitly authorized. A task being discussed or designed does not automatically authorize implementation.

**Active scope:** The specific task, paths and operation types that are permitted under a particular authorization.

**Manifest:** A structured file—often YAML—that records information in a predictable, machine-readable format.

**Enforcement:** A technical control that actually prevents or blocks an action. A written statement or YAML entry does not enforce anything unless a verified mechanism reads and applies it.

**Least privilege:** Give a task only the minimum access and permissions it needs; avoid broad permissions that are not necessary.

**Residual risk:** A risk that remains even after the selected controls are in place.

**PCR:** A Project Change Request. Under the approved RAA design, RAA can recommend that a finding be considered for PCR, but cannot create or approve one.

# **4\. What will Claude Code inspect?**

## **4.1 Existing permission controls**

Claude Code will inspect the current project and relevant configuration to identify existing permissions. It will check whether allow, ask and deny rules exist and assess whether the current permission model can support RAA's read-only boundary.

Important: the report must distinguish what it directly verifies from assumptions. For example, a configuration entry is evidence that a rule is configured; it is not automatically proof that every possible action is blocked in practice.

## **4.2 Whether a manifest adds value**

The assessment considers whether a manifest would clearly identify the active task, applicable authorization, allowed paths and allowed operation types. It must also consider whether the manifest would merely duplicate existing governance information or create another source that could conflict with GOV-001, GOV-002 or CLAUDE.md.

A manifest may help people and tools understand scope. However, unless a verified technical control checks the manifest before actions occur, it should be treated as a declaration—not as an enforcement mechanism.

# **5\. The three options being compared**

## **Option A — Existing controls only**

Use Claude Code permissions together with human authorization records. This avoids introducing another configuration file, but the assessment must identify any gaps in the existing controls.

## **Option B — Add a manifest as a scope declaration**

Introduce the manifest as an additional record of task scope, without claiming that it independently enforces permissions. This may improve clarity, but adds maintenance and consistency responsibilities.

## **Option C — Defer the manifest**

Do not introduce it now. Revisit the question only if the assessment identifies a demonstrated control gap that the existing controls cannot adequately address.

# **6\. How to judge the recommendation**

A useful recommendation should answer all of the following:

* Does the current permission model technically support the RAA read-only boundary?  
* What is verified, and what remains unverified?  
* Would a manifest add a real control or mainly duplicate documentation?  
* Could the manifest conflict with the human authorization records or other governance sources?  
* What risks remain under the recommended approach?  
* Does the recommendation require another governance decision?

Do not decide in advance that the manifest is necessary. The purpose of HD-05 is to examine the evidence and then recommend whether to adopt, defer or reject it.

# **7\. How to run the assessment safely**

1. Open the correct banking customer onboarding repository in Claude Code.  
2. Confirm that Claude Code is in Plan mode for this read-only inspection.  
3. Copy the complete prompt in Section 9 below and submit it in Claude Code.  
4. Allow Claude Code to inspect the specified governance and configuration material without editing it.  
5. Read the report and check that it distinguishes verified facts from assumptions.  
6. Bring the complete report back to ChatGPT for review before making or recording an HD-05 decision.

# **8\. What this assessment does NOT authorize**

* Creating the Active-Scope Manifest.  
* Changing Claude Code permissions or settings.  
* Creating or modifying Rules, Skills or Hooks.  
* Editing CLAUDE.md, GOV-001 or GOV-002.  
* Installing dependencies or creating validator scripts.  
* Staging, committing, discarding, moving or renaming files.  
* Starting Task 8.3 implementation.

**Governance reminder:** The assessment is read-only. Its recommendation does not itself close HD-05 or authorize implementation. A human decision and the required governance process remain necessary.

# **9\. Exact Claude Code prompt**

Copy the prompt below in full. It is reproduced from the supplied prompt, preserving its wording and structure.

\# Task 8 — HD-05: Active-Scope Manifest Necessity Assessment  
   
\#\# Objective  
   
Conduct a read-only assessment to determine whether the proposed Active-Scope Manifest (\`.claude/harness/active-scope.yaml\`) is necessary for the Repository Assurance Assistant (RAA).  
   
The approved RAA design decisions are recorded in GOV-001 under HRD-029:  
   
\- RAA operates as engineering-time Harness capabilities within the main Claude Code session.  
\- RAA uses reviewed Rules and text-only Skills.  
\- RAA is read-only by default.  
\- RAA does not autonomously correct repository defects.  
\- Assurance reports are session-only.  
\- RAA may recommend that findings be considered for PCR, but cannot create, register, approve or change PCR status.  
\- No standalone application or Agent SDK implementation is included.  
   
\#\# Strict execution boundaries  
   
1\. Read-only inspection and response-only reporting.  
2\. Do not create or modify any files.  
3\. Do not modify CLAUDE.md, GOV-001, GOV-002, settings, permissions, Rules, Skills or Hooks.  
4\. Do not install dependencies or run Git write operations.  
5\. Do not stage, commit, discard, move or rename files.  
6\. Do not implement the proposed manifest.  
7\. Do not treat this assessment as authorization for Task 8.3.  
   
\#\# Assessment questions  
   
\#\#\# 1\. Existing permission controls  
   
Inspect the current project and relevant Claude Code configuration.  
   
Determine:  
   
\- What permissions currently exist?  
\- Are deny and ask rules configured?  
\- Can the existing permission model enforce the approved RAA read-only boundary?  
\- What risks remain if only permission controls are used?  
   
Distinguish verified configuration from assumptions.  
   
\#\#\# 2\. Necessity of an Active-Scope Manifest  
   
Assess whether a separate manifest would provide meaningful additional protection.  
   
Consider whether it would:  
   
\- Identify the currently authorized task.  
\- Define permitted repository paths.  
\- Define permitted operation types.  
\- Identify the applicable authorization record.  
\- Prevent work from exceeding an approved scope.  
\- Introduce additional complexity or conflicting sources of authority.  
   
Do not assume that a manifest can technically enforce restrictions merely because it describes them.  
   
\#\#\# 3\. Governance consistency  
   
Review the relevant requirements in:  
   
\- GOV-001, including HRD-027, HRD-028 and HRD-029.  
\- GOV-002.  
\- CLAUDE.md, particularly the governance, permission and Harness-related sections.  
\- H-01 and H-03.  
\- Relevant Task 8.1 and Task 8.2 findings.  
   
Identify any conflicts or missing governance decisions.  
   
\#\#\# 4\. Alternatives  
   
Compare these three approaches:  
   
A. Use existing Claude Code permissions and human authorization records only.  
   
B. Introduce an Active-Scope Manifest as an additional scope declaration, without claiming it independently enforces permissions.  
   
C. Defer the manifest and revisit it only if a demonstrated control gap requires it.  
   
Compare their benefits, limitations, governance implications and implementation complexity.  
   
\#\#\# 5\. Recommendation  
   
Recommend one option and explain:  
   
\- Why it is appropriate for RAA.  
\- Whether it provides sufficient least-privilege protection.  
\- What residual risks remain.  
\- Whether any additional governance decision is required.  
   
If the recommendation is to defer or reject the manifest, explain how the read-only boundary will still be maintained.  
   
\#\# Required report format  
   
1\. Executive conclusion.  
2\. Verified current configuration.  
3\. Existing permission-control assessment.  
4\. Active-Scope Manifest necessity assessment.  
5\. Options comparison (A, B and C).  
6\. Recommended approach.  
7\. Residual risks and unresolved questions.  
8\. Proposed HD-05 disposition.  
9\. Explicit statement confirming no files, settings, permissions or Git state were modified.  
   
\#\# Important governance rules  
   
\- Do not create a new HRD or AUTH record.  
\- Do not close HD-05 yourself.  
\- Do not convert recommendations into approved decisions.  
\- Do not assume the manifest is necessary.  
\- Do not claim that documentation alone enforces technical controls.  
\- Keep Task 8.3 unauthorized.  
   
Return the report in the Claude Code session only.

# **10\. Checklist before returning the report**

☐ The report includes all nine required sections.

☐ It identifies the actual permission configuration inspected.

☐ It separates verified facts from assumptions.

☐ It compares Options A, B and C.

☐ It explains the limits of a manifest as a declaration versus a technical enforcement control.

☐ It confirms that no files, settings, permissions or Git state were modified.

☐ It does not claim that HD-05 is closed or that Task 8.3 is authorized.

# **11\. Short glossary**

**HD-05:** The governance decision item assessing whether an Active-Scope Manifest is needed.

**H-01:** The accepted least-privilege permission policy; its technical enforcement must be verified.

**H-03:** The accepted operating-mode policy: Plan mode for inspection/design; Default mode with permission prompts for separately authorized implementation/validation; no Auto Mode until the environment mismatch is corrected and verified.

**GOV-001:** The decision and baseline log containing governance decisions and authorization records.

**GOV-002:** The governance register referenced by the assessment.

**HRD-029:** The governance record containing the approved RAA design decisions.

**AUTH:** An authorization record specifying a permitted scope of work.

**Task 8.3:** The subsequent implementation-scope and authorization stage; it remains unauthorized until separately approved.

*End of guide*