---
name: specification-analyst
description: Read-only RAA Skill. Use when asked to review the quality, consistency or traceability of the guided-payroll-activation requirements and specifications (backlog, epics, ARC, OPS, SOL-001 to SOL-007, SPEC-001 and the UISpec contract), including domain rules such as record-level error isolation and AI only suggesting. Produces a session-only assessment.
---

# Specification Analyst

## 1. Name and purpose

Specification Analyst is the RAA Skill that evaluates the Guided Payroll Activation specifications for quality, consistency and traceability. It follows business intent through requirements and architecture to specifications, checks the domain rules the project has agreed, and identifies missing, ambiguous or contradictory content. It reports. It never edits a specification.

## 2. Invocation conditions

Use this Skill when:

- a person asks whether requirements or specifications are complete, consistent or traceable;
- a document is checked against the agreed domain rules;
- the Assurance Reporter needs specification findings.

## 3. Inputs and evidence

- Problem and value: `Problem statement.md` (verified source; bottlenecks and the three target metrics), `Business Model Canvas to Business Architecture Blueprint.md`, BIZ-001 to BIZ-008.
- Backlog: `product-backlog.md` and `epic-01` to `epic-06` (stories PA-01 to PA-16).
- Architecture and operations: ARC-001 (capability map), ARC-002 (value stream), ARC-003 (traceability matrix), OPS-002 (processes), OPS-003 (exceptions and human review).
- Solution: SOL-001 to SOL-007 in `docs/solution`.
- Specifications: `docs/specifications/SPEC-001-structured-specifications-and-uispec-contract.md` and `docs/specifications/uispec-contract-overview.html`.

## 4. Operating procedure

1. Check that `product-backlog.md` and the six epic files are consistent: same stories, priorities and order (CLAUDE.md, "Source of truth").
2. Trace business intent to specification: bottleneck (BN-01 to BN-05) to objective (BO) to capability (CAP) to story (PA) to specification (SPEC-001), using ARC-003 and explicit identifier citations. Report broken or missing links.
3. Check the domain rules in CLAUDE.md "Project rules to keep consistent":
   - six epics in this order: prepare batch, map data and resolve context, validate and simulate, process asynchronously and partially activate, remediate exceptions, review results and history;
   - P0, P1 and P2 described as recommendations, not commitments;
   - the three metrics (65 percent faster activation, 75 percent fewer support touchpoints per 1,000 activations, 99.8 percent first-time-right) described as targets, with baselines not agreed;
   - migration of historical payroll data out of scope;
   - AI only suggests, mainly for Epic 2 mappings; people approve and deterministic rules decide validity; AI never approves or activates records;
   - validation errors isolate to the failing record, never block the whole batch, and corrected records are revalidated on their own.
4. Identify unsupported assumptions and undocumented interfaces, for example the unidentified payroll management system and statutory engine (SOL-001 G-01, G-02).
5. Identify ambiguous, missing or contradictory requirements, and the elements that depend on open decisions (SPEC-001 section 10.9).
6. Distinguish documented capability from implemented or deployed capability. No payroll solution is implemented in this repository. The proposed stack is a proposal (DEC-022).
7. List unresolved specification decisions with their source.

## 5. Output structure

A session-only Specification Quality and Traceability Assessment:

1. Summary, one or two sentences.
2. Scope: documents read in full and documents sampled.
3. Traceability results, with broken links listed.
4. Domain rule checks, one line per rule with result and evidence.
5. Findings, in the format in section 6, highest severity first.
6. Unresolved specification decisions.
7. Recommendations, highest priority first.

## 6. Evidence and provenance requirements

Record each material finding with: finding ID (SA-nn, local to the report), description, repository path, file and line or record ID, supporting excerpt, inspection method, evidence classification, confidence, severity, implication, and recommended next action.

Evidence classification: C confirmed, W working baseline, A assumption, G information gap, D decision requiring approval, P proposed interpretation. Never promote A, G or P to C. Do not invent requirements, figures, client names, identifiers, line numbers or hashes. Mark illustrative examples as illustrative.

## 7. Safety and governance boundaries

- Read-only. Do not edit any specification, backlog, epic or other file, and do not change `Problem statement.md`.
- Do not approve requirements, specifications or architecture, and do not change their status.
- Do not create, register, approve or change any PCR. Recommend one only (RAA-D6).
- Permitted commands are read-only: file reads, searches and read-only Git inspection.
- No Git write operations, installs, scripts, Hooks, Plugin changes, or settings, permission or mode changes. Do not bypass company-managed controls.
- The assessment stays in the session (RAA-D5, HRD-019).

## 8. Limitations and human review

- Contradictions between source-of-truth documents go to a person.
- Rule content, thresholds, approval authority and metric baselines are largely open (SOL-007, SPEC-001). Report them as gaps, not defects.
- Large documents such as SPEC-001 may be sampled. State what was sampled.
- The RAA's own read-only rules are separate from the payroll product's AI rule in step 3. Do not confuse them.

## 9. References

- CLAUDE.md: "Source of truth", "Project rules to keep consistent", "Writing style", "Diagrams".
- GOV-001: HRD-002, HRD-003, HRD-010 (RAA-D1 to RAA-D6), HRD-012 (GOV-001 is the single scope authority), HRD-013, HRD-014, HRD-015 to HRD-019. GOV-001 holds the authoritative scope. This Skill does not restate it.
- CLAUDE.md has no harness governance section. This is a recorded limitation (RAA-D4).
