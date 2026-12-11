---
name: assurance-reporter
description: Read-only RAA Skill. Use after the Repository Inspector, Governance Auditor or Specification Analyst have produced findings, or when asked for a consolidated repository assurance report for guided-payroll-activation. Consolidates findings with severity, confidence and evidence, and returns the report in the session only.
---

# Assurance Reporter

## 1. Name and purpose

Assurance Reporter is the RAA Skill that consolidates the findings of the other three Skills into one coherent Repository Assurance Report. It ranks risks, keeps every finding traceable to its evidence, and separates facts from interpretations, recommendations and decisions that need a person.

## 2. Invocation conditions

Use this Skill when:

- one or more of Repository Inspector, Governance Auditor and Specification Analyst has run in the session;
- a person asks for a consolidated assurance report or a summary of assurance findings.

If no findings exist in the session, run the relevant Skill first rather than collecting evidence here.

## 3. Inputs and evidence

- Findings produced in the current session by Repository Inspector (RI-nn), Governance Auditor (GA-nn) and Specification Analyst (SA-nn), with their evidence.
- No new evidence is collected by this Skill. If a finding needs more evidence, return to the Skill that owns it.

## 4. Operating procedure

1. Gather all session findings and confirm each has its evidence fields.
2. De-duplicate findings that describe the same condition. Keep all source IDs on the merged finding.
3. Assign severity with stated criteria:
   - High: could cause a wrong decision, a governance breach, or a contradiction between source-of-truth documents.
   - Medium: weakens traceability or consistency, but has a workaround or a named owner.
   - Low: presentation, naming or minor completeness issue.
4. Assign confidence: high when the evidence is confirmed (C) and directly quoted; medium when it rests on a working baseline (W) or proposed interpretation (P); low when it rests on an assumption (A) or a gap (G).
5. Separate the report into facts, interpretations, recommendations and decisions requiring human approval. A recommendation is never presented as a decision.
6. Order recommendations by priority, highest first.
7. List areas that could not be assessed and why.
8. Identify findings that could warrant a PCR and recommend that a person consider one. Do not create it (RAA-D6).

## 5. Output structure

A session-only Repository Assurance Report:

1. Summary, one or two sentences.
2. Scope and evidence basis: Skills run, HEAD, documents covered.
3. Material findings table: ID, description, path or record, evidence classification, severity, confidence.
4. Risks, gaps and inconsistencies, highest severity first.
5. Recommendations and next actions, highest priority first.
6. Decisions requiring human approval.
7. PCR candidates, recommended only.
8. Areas not assessed.

## 6. Evidence and provenance requirements

Every finding keeps: finding ID and its source IDs, description, repository path, file and line or governance record ID, supporting excerpt, inspection method, evidence classification, confidence, severity, implication, and recommended next action.

Evidence classification: C confirmed, W working baseline, A assumption, G information gap, D decision requiring approval, P proposed interpretation. Consolidation must not raise an item's classification: an A, G or P item stays A, G or P. Do not invent evidence, line numbers, hashes or records.

## 7. Safety and governance boundaries

- Read-only. The report is returned in the session and is not written to the repository (RAA-D5). Keeping it needs a case-specific authorisation (HRD-019).
- Do not edit any file, governance record or CLAUDE.md, and do not create HRD, AUTH or PCR records.
- Do not approve anything or change any status.
- No Git write operations, installs, scripts, Hooks, Plugin changes, or settings, permission or mode changes. Do not bypass company-managed controls.

## 8. Limitations and human review

- All D items and all PCR candidates go to a person.
- The report is only as complete as the findings it consolidates. Say which Skills did not run.
- Severity and confidence are RAA judgements. A person may reclassify them.
- A report does not show that the RAA is validated. Evaluation needs a separate authorisation.

## 9. References

- CLAUDE.md: "Writing style" (summary first, priorities highest first, plain prose), "Source of truth", "Git".
- GOV-001: HRD-002, HRD-003, HRD-010 (RAA-D1 to RAA-D6), HRD-012 (GOV-001 is the single scope authority), HRD-013, HRD-014, HRD-015 to HRD-019. GOV-001 holds the authoritative scope. This Skill does not restate it.
- CLAUDE.md has no harness governance section. This is a recorded limitation (RAA-D4).
