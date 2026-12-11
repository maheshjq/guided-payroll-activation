**TASK 8 — HD-06**

# **Rules Mechanism Assessment**

*Beginner-Friendly Learning & Execution Guide*

Purpose: understand the three ways Claude Code project instructions may be organised, learn what HD-06 needs to establish, and run a safe read-only assessment before deciding on an approach.

# **1\. What is HD-06 about?**

HD-06 asks where the Repository Assurance Assistant (RAA) governance Rules should be organised. It compares three alternatives: nested CLAUDE.md files, separate files under .claude/rules/, or keeping the existing root CLAUDE.md as the only instruction file.

This is an assessment, not an implementation task. Claude Code must inspect the repository and locally available documentation, compare the alternatives, and recommend an approach. It must not create a .claude directory or any Rules.

# **2\. Why does the Rules mechanism matter?**

Rules are instructions that guide how Claude Code should work in a project or in a particular part of a project. A clear structure can make instructions easier to find and maintain. A poor structure can create duplication, contradictions or uncertainty about which instruction applies.

For this programme, governance authority must remain clear: GOV-001 AUTH records determine what work is authorized. CLAUDE.md and any Rules can explain working constraints, but they must not create a separate authorization authority.

# **3\. The three alternatives in simple terms**

## **Option A — Nested CLAUDE.md files**

A project can place additional CLAUDE.md instruction files inside subdirectories. The assessment must establish how the installed Claude Code version discovers and applies these files, including their scope and interaction with the root CLAUDE.md.

Potential advantage: instructions can be placed close to the part of the repository they concern. Potential concern: the same governance instruction might be repeated or differ between directories.

## **Option B — Separate files under .claude/rules/**

This approach organises Rules as separate files in a dedicated project directory. Depending on verified Claude Code support, Rules may be reusable or scoped to particular paths.

Potential advantage: a modular structure can be easier to maintain as the number of Rules grows. Potential concern: compatibility, loading behaviour and path-specific frontmatter must be verified for the actual installed version.

## **Option C — Existing CLAUDE.md sections only**

Keep the existing root CLAUDE.md as the place for project instructions and organise any needed guidance within its existing sections.

Potential advantage: simple and avoids creating new files or directories. Potential concern: as instructions grow, one file may become harder to navigate and maintain.

# **4\. Key concepts explained**

**Root CLAUDE.md:** The main project-level instruction file at the repository root.

**Nested CLAUDE.md:** An additional instruction file located inside a subdirectory.

**.claude/rules/:** A proposed project directory for separate Rule files; its support must be checked in the installed environment.

**Path-specific Rule:** A Rule intended to apply only to files or folders matching a specified path pattern.

**Frontmatter:** Metadata at the beginning of a text file, often written between delimiter lines, that may configure how the file is interpreted.

**Precedence:** Which instruction takes priority if two instructions appear to conflict.

**Source of authority:** The record or system that officially determines a decision. For task authorization in this project, GOV-001 AUTH records remain authoritative.

**Information gap:** A question that cannot be answered from the evidence inspected.

**Read-only assessment:** Inspection and reporting without changing repository files, settings, permissions or Git state.

# **5\. Approved RAA design context**

The approved RAA design decisions are recorded in GOV-001 under HRD-029. HD-05 was subsequently recorded as DEFERRED under HRD-030.

* RAA operates as engineering-time Harness capabilities within the main Claude Code session.  
* RAA uses reviewed Rules and text-only Skills.  
* RAA does not operate as a standalone application or Agent SDK implementation.  
* The Active-Scope Manifest is deferred.  
* GOV-001 AUTH records remain the sole authority for task scope and authorization.  
* Assurance reports are session-only.  
* RAA may recommend that findings be considered for PCR but cannot create, register, approve or change PCR status.

**Important:** These design decisions do not authorize implementation of Rules or Skills.

# **6\. What Claude Code must verify**

* The actual location and contents of the current root CLAUDE.md.  
* Whether a .claude/ directory, nested CLAUDE.md files or .claude/rules/ files already exist.  
* The installed Claude Code version and locally available documentation.  
* Whether nested CLAUDE.md and .claude/rules/ are supported in that version.  
* Whether path-specific Rules and their frontmatter are supported.  
* How Rules are loaded and how conflicts or precedence are handled.  
* Which existing governance instructions must remain authoritative and which could be modularised.

The assessment must not rely on general internet descriptions or documentation for a different version as proof of current support. If local evidence is unavailable, it must report an information gap.

# **7\. How to compare the alternatives**

**Maintainability:** Will instructions be easy to update without repeating the same rule in several places?

**Scope:** Can the approach apply instructions only where they are relevant, if required?

**Governance consistency:** Will GOV-001 remain the sole authority for task authorization?

**Conflict risk:** Could two files contain contradictory instructions?

**Compatibility:** Does the installed Claude Code version demonstrably support the mechanism?

**Complexity:** Does the benefit justify the extra files, structure and maintenance?

# **8\. How to run the assessment safely**

1. Open the correct banking customer onboarding repository in Claude Code.  
2. Use Plan mode for the read-only inspection.  
3. Copy the complete prompt in Section 10 and submit it in Claude Code.  
4. Allow inspection only. Do not approve any request to create or edit files, change settings, install dependencies or perform Git writes.  
5. Check that the report identifies the installed version and cites local evidence for claimed capabilities.  
6. Bring the completed report back for review before deciding or recording HD-06.

# **9\. What this assessment does NOT authorize**

* Creating a .claude/ directory or .claude/rules/ files.  
* Creating nested CLAUDE.md files.  
* Editing the existing CLAUDE.md.  
* Creating or modifying Rules, Skills or Hooks.  
* Changing settings or permissions.  
* Installing dependencies or running Git write operations.  
* Starting Task 8.3 implementation.

**Governance reminder:** The assessment can recommend an approach, but it cannot approve that approach, close HD-06, or authorize implementation. Those require an explicit human decision and the applicable governance record.

# **10\. Exact Claude Code prompt**

The complete prompt below is reproduced from the user's supplied text, preserving its wording and structure.

\# Task 8 — HD-06: Rules Mechanism Assessment  
   
\#\# Objective  
   
Conduct a read-only assessment to determine the most appropriate mechanism for organising and applying governance Rules for the Repository Assurance Assistant (RAA).  
   
The assessment must compare:  
   
A. Nested CLAUDE.md files.  
B. Separate files under \`.claude/rules/\`.  
C. Existing CLAUDE.md sections only.  
   
The approved RAA design decisions are recorded in GOV-001 under HRD-029, with HD-05 subsequently recorded as DEFERRED under HRD-030.  
   
\#\# Approved RAA design context  
   
\- RAA operates as engineering-time Harness capabilities within the main Claude Code session.  
\- RAA uses reviewed Rules and text-only Skills.  
\- RAA does not operate as a standalone application or Agent SDK implementation.  
\- The Active-Scope Manifest is deferred.  
\- GOV-001 AUTH records remain the sole authority for task scope and authorization.  
\- Assurance reports are session-only.  
\- RAA may recommend that findings be considered for PCR but cannot create, register, approve or change PCR status.  
   
Do not interpret these decisions as authorization to implement Rules or Skills.  
   
\#\# Strict execution boundaries  
   
1\. Read-only inspection and response-only reporting.  
2\. Do not create or modify files.  
3\. Do not modify CLAUDE.md, GOV-001, GOV-002, settings, permissions, Rules, Skills or Hooks.  
4\. Do not create a \`.claude/\` directory.  
5\. Do not install dependencies or run Git write operations.  
6\. Do not stage, commit, discard, move or rename files.  
7\. Do not implement any proposed Rules mechanism.  
8\. Do not treat this assessment as authorization for Task 8.3.  
   
\#\# Assessment questions  
   
\#\#\# 1\. Existing repository structure  
   
Inspect the current repository.  
   
Determine:  
   
\- Where does the existing CLAUDE.md reside?  
\- Does a \`.claude/\` directory currently exist?  
\- Are nested CLAUDE.md files present?  
\- Are any \`.claude/rules/\` files present?  
\- What existing governance and engineering instructions are already documented?  
\- Are there any existing conventions that a new Rules mechanism must preserve?  
   
Distinguish verified facts from assumptions.  
   
\#\#\# 2\. Claude Code Rules capabilities  
   
Inspect the locally available Claude Code documentation and version information.  
   
Determine whether the current environment supports:  
   
\- Root-level CLAUDE.md instructions.  
\- Nested CLAUDE.md instructions.  
\- \`.claude/rules/\` files.  
\- Path-specific Rules using supported frontmatter or configuration.  
\- Rule loading and precedence behaviour.  
\- Any relevant limitations or conflicts between these mechanisms.  
   
Use actual local documentation where available.  
   
Do not assume that a capability is supported merely because it is described in an external or different-version reference.  
   
If behaviour cannot be verified, identify it as an information gap.  
   
\#\#\# 3\. Governance requirements  
   
Review:  
   
\- GOV-001, particularly HRD-027 to HRD-030 and applicable AUTH records.  
\- GOV-002.  
\- CLAUDE.md governance, permission and Harness sections.  
\- RAA-D1 to RAA-D6.  
\- H-01 and H-03.  
\- Task 8.1 and Task 8.2 assessment findings.  
\- Relevant unresolved Task 6 decisions.  
   
Determine:  
   
\- Which governance instructions should remain authoritative in the root CLAUDE.md?  
\- Which instructions could be separated into reusable Rules?  
\- Would nested CLAUDE.md files create duplicated or conflicting instructions?  
\- How should Rules relate to GOV-001 authorization records?  
\- Would the proposed approach introduce a second source of governance authority?  
   
Do not silently resolve existing governance conflicts.  
   
\#\#\# 4\. Compare the three alternatives  
   
Assess:  
   
\*\*Option A — Nested CLAUDE.md files\*\*  
   
Consider:  
\- Scope and inheritance behaviour.  
\- Maintainability.  
\- Risk of duplicated instructions.  
\- Suitability for RAA.  
   
\*\*Option B — \`.claude/rules/\`\*\*  
   
Consider:  
\- Supported structure and file format.  
\- Path-specific Rules.  
\- Reusability and maintainability.  
\- Whether it can coexist with the root CLAUDE.md.  
\- Compatibility with the verified Claude Code version.  
   
\*\*Option C — Existing CLAUDE.md only\*\*  
   
Consider:  
\- Simplicity.  
\- Preservation of the current governance baseline.  
\- Maintainability as Rules increase.  
\- Whether this is sufficient for the current RAA scope.  
   
Compare benefits, limitations, risks, governance implications and implementation complexity.  
   
\#\#\# 5\. Recommendation  
   
Recommend one option for the current RAA scope.  
   
Explain:  
   
\- Why it is appropriate.  
\- How it preserves CLAUDE.md as the governing project instruction source.  
\- How it avoids conflicting or duplicated governance instructions.  
\- How it supports future growth without prematurely introducing complexity.  
\- What technical behaviour still needs verification.  
   
Do not create or modify any Rules.  
   
\#\# Required report format  
   
1\. Executive conclusion.  
2\. Verified repository structure.  
3\. Verified Claude Code Rules capabilities.  
4\. Governance requirements and constraints.  
5\. Options comparison (A, B and C).  
6\. Recommended approach.  
7\. Residual risks and information gaps.  
8\. Proposed HD-06 disposition.  
9\. Explicit confirmation that no files, settings, permissions or Git state were modified.  
   
\#\# Important governance rules  
   
\- Do not create a new HRD or AUTH record.  
\- Do not close HD-06 yourself.  
\- Do not convert recommendations into approved decisions.  
\- Do not assume unsupported Claude Code behaviour.  
\- Do not introduce new governance authority outside GOV-001.  
\- Keep Task 8.3 unauthorized.  
   
Return the report in the Claude Code session only.

# **11\. Checklist before returning the report**

☐ All nine required report sections are included.

☐ Repository structure is verified, not guessed.

☐ Claude Code capabilities are supported by local documentation or clearly marked as gaps.

☐ Options A, B and C are compared fairly.

☐ GOV-001 remains the sole authority for task authorization.

☐ No files, settings, permissions or Git state were modified.

☐ HD-06 is not claimed to be closed and Task 8.3 remains unauthorized.

# **12\. Short glossary**

**HD-06:** The decision item assessing how project governance Rules should be organised.

**RAA:** Repository Assurance Assistant, an engineering-time repository assurance capability.

**GOV-001:** The decision and baseline log; its AUTH records remain the authority for task scope and authorization.

**HRD-029:** The record containing the approved RAA design decisions.

**HRD-030:** The record that deferred the Active-Scope Manifest under HD-05.

**H-01:** The accepted least-privilege permission policy; technical enforcement remains to be verified.

**H-03:** The accepted operating-mode policy: Plan mode for inspection/design; Default mode with permission prompts for separately authorized implementation/validation; no Auto Mode until the environment mismatch is corrected and verified.

**Task 8.3:** The implementation-scope and authorization stage; it remains unauthorized until separately approved.

*End of guide*