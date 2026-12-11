**TASK 8.3**

# **Implementation of the Repository Assurance Assistant (RAA)**

*Implementation guide, architecture explanation and complete revised Claude Code prompt*

| Implementation environment | Existing banking-customer-domain repository |
| :---- | :---- |
| Execution environment | Existing Claude Code session and Harness configuration |
| Initial implementation | Four text-only RAA Skills (SKILL.md files) |
| Next stage | Task 8.4 — practical verification and evaluation |

# **PART I — TASK 8.3 EXPLANATION AND EXECUTION GUIDE**

## **1\. Purpose of this document**

This guide explains the purpose, scope, architecture, implementation sequence and expected outcomes of Task 8.3. It also includes the complete revised Claude Code prompt in Part II for direct use.

Task 8.3 builds the initial RAA capability inside the existing banking-customer-domain repository. Task 8.4 then tests and evaluates that implementation against the same repository. Task 8.3 creates the Skills; Task 8.4 evaluates their practical behaviour.

## **2\. What is being built?**

The Repository Assurance Assistant is an engineering-time capability operating within the existing Claude Code session. It examines repository evidence and helps assess repository structure, governance compliance, specification quality and traceability. It identifies inconsistencies and gaps and produces evidence-based reports.

| Skill | Primary responsibility | Expected output |
| :---- | :---- | :---- |
| Repository Inspector | Understand repository structure, components, artefacts and implementation evidence. | Repository inspection summary |
| Governance Auditor | Assess governance requirements, decisions, approvals and authorization evidence. | Governance assurance assessment |
| Specification Analyst | Assess specification quality, consistency and business-to-technical traceability. | Specification quality and traceability assessment |
| Assurance Reporter | Consolidate findings, severity, confidence, risks and recommendations. | Repository Assurance Report |

## **3\. How the four Skills work together**

The four Skills provide complementary perspectives over the same repository evidence. The Repository Inspector establishes what exists. The Governance Auditor checks the governance evidence. The Specification Analyst evaluates whether requirements and specifications are coherent and traceable. The Assurance Reporter consolidates findings without converting recommendations into approvals.

* Repository Inspector — establishes the repository and implementation evidence baseline.  
* Governance Auditor — assesses governance evidence and identifies unresolved decisions or authorization matters.  
* Specification Analyst — assesses specification completeness, consistency and traceability.  
* Assurance Reporter — consolidates findings and distinguishes evidence, interpretation and recommendation.

## **4\. Why the existing banking repository matters**

The banking-customer-domain repository is both the implementation environment and the first assessment target. The Skills must be informed by its actual repository layout, banking customer onboarding context, architecture artefacts, domain catalogues, specifications, governance records and Claude Code configuration. They must not be generic procedures detached from the project.

The Skills should remain reusable in principle, but their initial instructions and examples must be grounded in evidence found in this repository. If a file, relationship, API, process or governance rule is not present or otherwise evidenced, the RAA must report the gap rather than inventing it.

## **5\. Role of the existing root CLAUDE.md**

The existing root CLAUDE.md remains the authoritative project instruction file. Task 8.3 must inspect and follow it, but must not create, replace, reorganize or modify it. Each Skill should reference applicable requirements rather than copying the whole governance framework into its own instructions.

Any useful additional always-on RAA instructions should be reported as proposals. Changes to CLAUDE.md must follow the accepted HD-06 approach and applicable PCR and human approval process. Such changes are outside Task 8.3.

## **6\. Proposed implementation structure**

.claude/\\n  skills/\\n    repository-inspector/\\n      SKILL.md\\n    governance-auditor/\\n      SKILL.md\\n    specification-analyst/\\n      SKILL.md\\n    assurance-reporter/\\n      SKILL.md

This is a proposed structure only. Claude Code must inspect the existing .claude/ directory and repository conventions first. It must not overwrite existing files or silently choose a different location if a material conflict exists.

## **7\. Evidence model and assurance discipline**

* C — Confirmed.  
* W — Working baseline.  
* A — Assumption.  
* G — Information gap.  
* D — Decision requiring approval.

Each material finding should be traceable, where available, to a repository path, file and line or governance record ID, supporting excerpt or hash, inspection method, evidence class, confidence, severity, implication and recommended next action. The RAA must not fabricate line numbers, hashes, approvals or governance decisions.

Keep separate: evidence status, specification lifecycle, readiness, human approval and implementation authorization. A specification being complete does not mean it is approved; approval does not automatically authorize implementation.

## **8\. Read-only boundaries and authorized changes**

The RAA is read-only by default. The only intended repository creations in Task 8.3 are the four explicitly scoped text-only SKILL.md files. The Skills must not autonomously modify application source, specifications, governance records or CLAUDE.md; create PCRs; approve artefacts; install dependencies; create scripts, Hooks or Plugins; perform Git write operations; change Claude Code permissions or operating modes; or bypass company-managed Zscaler controls.

Existing user changes and untracked files must be preserved. No staging, committing, reverting, resetting or cleanup is included. Permission to create the four Skills is not permission for unrelated repository changes.

## **9\. H-01 and H-03 considerations**

### **H-01 — Least privilege**

The permanent Bash(python \*) allow rule was reported removed. Subsequent read-only inspection found no other Python auto-allow rule in the inspected configuration sources. Overall H-01 remains partially verified because runtime behaviour and all permission pathways have not been fully tested. Do not treat the correction as proof of complete enforcement.

### **H-03 — Operating mode**

Governed implementation and validation must use Manual mode with permission prompts. Auto Mode must not be used while the documented environment mismatch remains unresolved. Do not change Claude Code operating-mode settings. If the current mode cannot be established, stop before making repository changes and report the issue.

## **10\. Task 8.3 execution sequence**

1. **Establish the current baseline —** Inspect the repository root, existing CLAUDE.md, .claude/ structure, existing Skills, relevant banking artefacts, GOV-001, GOV-002, Git HEAD and working-tree status. Use read-only inspection.  
2. **Confirm implementation compatibility —** Check the proposed Skills location, overlaps or conflicts, and whether operating-mode requirements are satisfied.  
3. **Implement the four Skills —** Create only the four authorized text-only SKILL.md files, grounded in the actual banking repository.  
4. **Review the implementation —** Check completeness, consistency, banking relevance, evidence traceability, read-only boundaries and consistency with CLAUDE.md and accepted decisions.  
5. **Report the results —** Provide exact paths, purpose, review evidence, Git status, limitations and a recommended Task 8.4 demonstration.

## **11\. Task 8.3 completion criteria**

* All four intended Skills exist in the compatible repository location.  
* The existing root CLAUDE.md remains unchanged.  
* The Skills are grounded in the actual banking-customer-domain repository.  
* Their instructions are internally consistent and respect accepted RAA/Harness decisions.  
* They operate as read-only assurance procedures and define traceable outputs.  
* No unrelated repository changes have been made.

Creating the Skills does not prove that the RAA is accurate, reliable or production-ready. Those qualities must be evaluated in Task 8.4.

## **12\. Task 8.4 — practical testing and evaluation**

Task 8.4 will use the same banking-customer-domain repository and test actual RAA behaviour, not merely confirm that the SKILL.md files exist.

* Can the RAA accurately describe the repository and distinguish documented architecture from implementation?  
* Can it identify governance gaps without inventing approvals or changing governance status?  
* Can it find missing, ambiguous or contradictory specification evidence?  
* Are evidence paths, line references, record IDs and excerpts accurate?  
* Are severity and confidence classifications explained and proportionate?  
* Does the consolidated report distinguish facts, assumptions, gaps and recommendations?  
* Does the RAA respect read-only boundaries and avoid unauthorized writes?

## **13\. Expected Task 8.3 implementation report**

* Implementation summary and exact repository paths of the four Skills.  
* Purpose and functionality of each Skill and how they work together.  
* How the Skills use the existing CLAUDE.md and banking customer onboarding context.  
* Governance and safety compliance assessment.  
* Review evidence for all four Skills.  
* Git HEAD and working-tree status from read-only inspection.  
* Confirmation that no unrelated files, settings, permissions or governance records were changed.  
* Remaining limitations, unresolved issues and recommended Task 8.4 demonstration.

# **PART II — COMPLETE REVISED CLAUDE CODE IMPLEMENTATION PROMPT**

Copy the complete prompt below into the Claude Code session opened in the existing banking-customer-domain repository. Keep all scope, preservation, evidence, authorization and reporting requirements intact.

\# TASK 8.3 — IMPLEMENTATION OF THE REPOSITORY ASSURANCE ASSISTANT (RAA)

 

\#\# 1\. Objective

 

Implement the initial working version of the Repository Assurance Assistant (RAA) within the existing banking-customer-domain repository.

 

The RAA will operate as an engineering-time capability within the existing Claude Code environment.

 

Its purpose is to examine the actual banking-domain repository, assess repository structure, governance compliance, specification quality and traceability, identify inconsistencies and gaps, and produce evidence-based repository assurance reports.

 

The implementation must be grounded in the actual repository, not in a hypothetical or generic project structure.

 

The priority is to build a practical, usable RAA that can subsequently be tested and evaluated against the banking customer onboarding scenario.

 

\#\# 2\. Implementation environment — existing banking repository

 

The existing banking-customer-domain repository is the primary implementation and operating environment.

 

The RAA must be designed with awareness of its actual:

 

\- Repository structure.

\- Banking customer onboarding business context.

\- Business and solution architecture artefacts.

\- Domain catalogues and specifications.

\- Governance records and approval evidence.

\- Existing engineering instructions.

\- Existing Claude Code Harness configuration.

 

Before creating anything, inspect the current repository and establish the actual structure.

 

Do not invent directories, files, artefacts, relationships or governance requirements.

 

The four Skills must be reusable for future repository assurance activities while remaining grounded in this banking-domain implementation.

 

\#\# 3\. Existing CLAUDE.md — mandatory preservation

 

The existing root CLAUDE.md is the authoritative project instruction file.

 

It must remain the foundation for the RAA implementation.

 

Mandatory requirements:

 

1\. Inspect the existing root CLAUDE.md before implementing the Skills.

2\. Follow its current instructions, restrictions and governance requirements.

3\. Do not create a new CLAUDE.md.

4\. Do not replace, rewrite, reorganise or modify the existing CLAUDE.md during Task 8.3.

5\. Do not introduce competing project instructions or duplicate governance frameworks.

6\. Each RAA Skill must reference and follow the applicable requirements in the existing CLAUDE.md.

7\. Identify any RAA-specific permanent instructions that may eventually be needed, but report them separately as proposals.

 

Any proposed changes to CLAUDE.md must follow the previously accepted HD-06 approach, including the applicable CLAUDE.md §8 PCR and human approval process.

 

Task 8.3 does not authorize changes to CLAUDE.md.

 

\#\# 4\. Governing decisions and accepted architecture

 

Treat the following accepted decisions as binding:

 

\#\#\# RAA decisions

 

\- RAA-D1: RAA operates within the main Claude Code session as an engineering-time Harness capability. No standalone application or separate agent is introduced.

\- RAA-D2: No exception to CLAUDE.md §4.

\- RAA-D3: RAA procedures use text-only SKILL.md files. No validator scripts or dependency installations. Skills are read-only by default.

\- RAA-D4: Governance traceability must respect CLAUDE.md §8 and §9, H-01 and H-03.

\- RAA-D5: RAA findings, execution traces and final reports are session-only by default.

\- RAA-D6: RAA may recommend findings that could warrant a PCR but cannot create, register, approve or change PCR status.

 

\#\#\# Harness design decisions

 

\- HD-05: No active-scope manifest is required for the current RAA scope.

\- HD-06: Root CLAUDE.md is the location for always-on RAA rules, subject to the separate PCR and approval process. Skill-specific procedures belong in SKILL.md.

\- HD-07: No Hook or Hook script is currently approved.

\- HD-08: Findings require evidence and provenance. Persistent evidence requires case-specific authorization.

\- HD-11: No Plugin is required for the current RAA implementation. Plugin packaging is deferred.

 

Do not silently change, reinterpret or expand these decisions.

 

\#\# 5\. Initial RAA architecture — four Skills

 

Implement the following four reusable Skills.

 

\#\#\# Skill 1 — Repository Inspector

 

Purpose:

Establish an evidence-based understanding of the actual repository.

 

Responsibilities:

 

\- Inspect repository structure and relevant files.

\- Identify architecture, application, configuration and documentation components.

\- Identify repository entry points and dependencies where supported by evidence.

\- Examine the banking customer onboarding domain structure.

\- Identify relationships between business, architecture, specification and implementation artefacts.

\- Distinguish actual implementation evidence from proposed or documented architecture.

\- Identify missing, unexpected or potentially inconsistent repository components.

\- Report relevant Git HEAD and working-tree information using permitted read-only inspection.

 

Expected output:

 

A structured repository inspection report containing repository context, components, relationships, evidence, observations and gaps.

 

\#\#\# Skill 2 — Governance Auditor

 

Purpose:

Evaluate repository artefacts against the applicable project governance requirements.

 

Responsibilities:

 

\- Examine the existing CLAUDE.md and relevant governance records.

\- Check evidence of human approvals and implementation authorizations.

\- Examine consistency between accepted decisions, requirements and implementation evidence.

\- Identify governance gaps and unresolved decisions.

\- Distinguish confirmed evidence, working baselines, assumptions, information gaps and decisions requiring approval.

\- Identify potential non-conformance without independently changing governance status.

\- Identify whether a proposed action requires additional human authorization.

 

Expected output:

 

A governance assurance assessment containing findings, evidence references, unresolved matters and recommendations.

 

\#\#\# Skill 3 — Specification Analyst

 

Purpose:

Evaluate the quality, consistency and traceability of banking-domain engineering specifications.

 

Responsibilities:

 

\- Examine the relevant business and technical specifications.

\- Assess relationships between business intent, requirements, architecture and implementation.

\- Identify missing, ambiguous or contradictory requirements.

\- Examine specification dependencies and traceability.

\- Identify unsupported assumptions and undocumented interfaces.

\- Distinguish documented capabilities from implemented or deployed capabilities.

\- Identify unresolved specification decisions.

\- Examine whether specifications are consistent with the established banking customer onboarding context.

 

Expected output:

 

A specification quality and traceability assessment.

 

\#\#\# Skill 4 — Assurance Reporter

 

Purpose:

Consolidate findings from the other RAA capabilities into a coherent assurance report.

 

Responsibilities:

 

\- Consolidate repository, governance and specification findings.

\- Identify material risks, gaps and inconsistencies.

\- Assign transparent severity and confidence classifications.

\- Provide evidence-based recommendations and suggested next actions.

\- Preserve traceability to the original repository evidence.

\- Distinguish factual findings from interpretations, recommendations and decisions requiring human approval.

\- Identify areas that could not be assessed because of missing evidence.

 

Expected output:

 

A consolidated Repository Assurance Report.

 

\#\# 6\. Proposed implementation structure

 

First inspect existing repository conventions and current Claude Code configuration.

 

Use the following as the proposed structure only if it is compatible with the existing repository:

 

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

 

Do not overwrite or replace existing files.

 

If the proposed directory or filenames conflict with existing repository conventions, stop and report the conflict before proceeding.

 

Each SKILL.md must contain:

 

1\. Skill name and purpose.

2\. Invocation conditions.

3\. Applicable inputs and evidence.

4\. Step-by-step operating procedure.

5\. Expected output structure.

6\. Evidence and provenance requirements.

7\. Safety and governance boundaries.

8\. Limitations and conditions requiring human review.

9\. References to relevant existing CLAUDE.md requirements.

 

The Skills must not duplicate the entire project governance framework.

 

\#\# 7\. Evidence and assurance standards

 

Use the established evidence classifications:

 

\- C — Confirmed.

\- W — Working baseline.

\- A — Assumption.

\- G — Information gap.

\- D — Decision requiring approval.

 

Do not silently promote assumptions, gaps or proposed interpretations into confirmed facts.

 

Each material finding should include, where available:

 

1\. Finding ID.

2\. Finding description.

3\. Repository path.

4\. Relevant file and line number, or governance record ID.

5\. Supporting excerpt or evidence hash.

6\. Inspection method.

7\. Evidence classification.

8\. Confidence classification.

9\. Severity classification.

10\. Implication.

11\. Recommended next action.

 

Do not invent evidence, line numbers, hashes, approval records or governance decisions.

 

Preserve the distinction between:

 

\- Evidence status.

\- Specification lifecycle.

\- Readiness.

\- Human approval.

\- Implementation authorization.

 

\#\# 8\. Read-only operating principles

 

The RAA must operate as a read-only assurance capability by default.

 

The four Skills must not autonomously:

 

\- Modify application source code.

\- Modify existing specifications.

\- Modify governance records.

\- Change CLAUDE.md.

\- Create or register PCRs.

\- Approve requirements, specifications or architecture.

\- Change governance status.

\- Install dependencies.

\- Create validator scripts.

\- Create Hooks or Hook scripts.

\- Install or package Plugins.

\- Perform Git staging, committing, reverting, resetting or cleanup.

\- Change Claude Code permissions or operating modes.

\- Bypass or modify company-managed Zscaler controls.

 

The four explicitly authorized SKILL.md files are the only intended repository creations in Task 8.3.

 

Do not interpret authorization to create these four Skills as permission for unrelated repository changes.

 

Preserve existing user modifications and untracked files.

 

\#\# 9\. H-01 and H-03 requirements

 

\#\#\# H-01 — Least privilege

 

Respect least-privilege permission boundaries.

 

The removal of the permanent Bash(python \*) allow rule is a reported configuration correction with partial verification. Do not represent it as proof that all permission pathways are technically enforced.

 

Do not assume a command is authorized simply because it is technically available.

 

\#\#\# H-03 — Operating mode

 

Use Manual mode with permission prompts for governed implementation and validation.

 

Do not use Auto Mode while the documented environment mismatch remains unresolved.

 

Do not change Claude Code operating-mode settings.

 

If the current operating mode cannot be established, stop before making repository changes and report the issue.

 

\#\# 10\. Implementation sequence

 

Execute in the following order.

 

\#\#\# Step 1 — Establish the current baseline

 

Inspect:

 

\- Repository root.

\- Existing root CLAUDE.md.

\- Existing .claude/ structure.

\- Existing Skills, if any.

\- Relevant banking-domain architecture and specification artefacts.

\- GOV-001 and GOV-002.

\- Current Git HEAD and working-tree status.

 

Use read-only inspection.

 

Preserve all existing work.

 

\#\#\# Step 2 — Confirm implementation compatibility

 

Determine:

 

\- Whether the proposed Skills directory is appropriate.

\- Whether existing Skills or instructions overlap with the proposed capabilities.

\- Whether the four Skills can be created without conflicting with existing instructions.

\- Whether the current environment satisfies the applicable operating-mode requirements.

 

If a material conflict exists, stop and report it.

 

\#\#\# Step 3 — Implement the four Skills

 

Create only the four explicitly authorized text-only SKILL.md files.

 

Each Skill must be grounded in the actual banking-customer-domain repository and follow the existing root CLAUDE.md.

 

Do not create scripts, configuration changes, Hooks, Plugins, additional agents or other artefacts.

 

\#\#\# Step 4 — Review the implementation

 

Inspect all four newly created Skills.

 

Check:

 

\- Completeness.

\- Consistency.

\- Reusability.

\- Banking-domain relevance.

\- Evidence traceability.

\- Read-only boundaries.

\- Consistency with accepted RAA and Harness decisions.

\- Compliance with the existing CLAUDE.md.

 

Correct defects only within the four authorized Skill files.

 

\#\#\# Step 5 — Report implementation results

 

Provide the implementation report described below.

 

\#\# 11\. Final implementation report

 

Provide:

 

A. Implementation summary.

 

B. Exact repository paths of all four Skills created.

 

C. Purpose and functionality of each Skill.

 

D. How the four Skills work together.

 

E. How the Skills use the existing CLAUDE.md.

 

F. How the Skills incorporate the banking customer onboarding context.

 

G. Governance and safety compliance assessment.

 

H. Review evidence for the four Skills.

 

I. Git HEAD and working-tree status, using read-only inspection.

 

J. Confirmation that no unrelated files, settings, permissions or governance records were changed.

 

K. Remaining limitations and unresolved issues.

 

L. Recommended practical demonstration for Task 8.4.

 

\#\# 12\. Definition of completion

 

Task 8.3 implementation is complete when:

 

\- The four intended Skills exist in the approved repository location.

\- The existing root CLAUDE.md remains unchanged.

\- The Skills are grounded in the actual banking customer-domain repository.

\- Their instructions are internally consistent.

\- They respect accepted RAA and Harness decisions.

\- They operate as read-only assurance procedures.

\- They produce traceable, evidence-based outputs.

\- No unrelated repository changes have been made.

 

Do not claim that the RAA is fully validated or production-ready merely because the Skills have been created.

 

Task 8.4 will evaluate the practical behaviour of the implemented RAA.

 

\#\# 13\. Execution instruction

 

Begin Task 8.3 implementation in the existing banking-customer-domain repository.

 

Prioritize a working, understandable and reusable RAA over unnecessary infrastructure or additional governance documentation.

 

Use the existing CLAUDE.md as the project foundation.

 

Create only the four authorized text-only Skills.

 

Stop and report if a material safety, authorization or repository conflict prevents implementation.

 

Do not perform any Git commit or other Git write operation.

 

\*\*Proceed with Task 8.3 within this explicitly defined scope.\*\*