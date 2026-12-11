---
name: repository-inspector
description: Read-only RAA Skill. Use at the start of a repository assurance run, or when asked to inspect, map or describe the structure of the guided-payroll-activation repository, its artefact families and their relationships. Produces a session-only inspection report.
---

# Repository Inspector

## 1. Name and purpose

Repository Inspector is the first Skill of the Repository Assurance Assistant (RAA). It establishes an evidence-based picture of what the repository actually contains: its structure, its artefact families, how they relate, and what is missing or unexpected. It inspects and reports. It never changes anything.

## 2. Invocation conditions

Use this Skill when:

- a repository assurance run starts, before the Governance Auditor or Specification Analyst;
- a person asks what the repository holds, how its documents link, or whether a file or component exists;
- another RAA Skill needs a current file inventory.

Do not use it to edit, reorganise or tidy the repository.

## 3. Inputs and evidence

- Git state: `git rev-parse HEAD`, `git status --short --branch`, `git ls-files`.
- Entry points: `README.md` (document guide and reading order), `requirements-document-map.md`, and `docs/repository/REPO-001-repository-architecture-and-maps.md`, sections 9 to 14.
- Artefact folders: `docs/business` (BIZ), `docs/architecture` (ARC), `docs/operations` (OPS), `docs/solution` (SOL), `docs/specifications` (SPEC), `docs/governance` (GOV-001), `docs/harness`, `docs/diagrams`, `docs/prompts`, `docs/learning` and `validation/`.
- Root documents: `Problem statement.md`, `Business Model Canvas to Business Architecture Blueprint.md`, `product-backlog.md`, `epic-01` to `epic-06`, `tech-stack.md`, `presentation-walkthrough.md`, `docs/solution-architecture.svg`.

## 4. Operating procedure

1. Record HEAD, branch, ahead or behind state, and working-tree status. Report modified or untracked files and leave them alone.
2. List tracked files with `git ls-files`. Compare the list with the README document guide and the REPO-001 inventory. Report files that are listed but missing, and files that exist but are not listed.
3. Classify each artefact by family: BIZ, ARC, OPS, SOL, SPEC, GOV, harness, prompts, learning guides, validation records, epics and backlog, diagrams.
4. State plainly that the repository has no application code, build or tests (CLAUDE.md, "What this repository is"). Where a component type is absent, say it is absent. Do not infer one.
5. Mark the Google Cloud stack in `tech-stack.md` and `docs/solution-architecture.svg` as a proposal, not a constraint (DEC-022).
6. Identify relationships between families from evidence only: README links, `requirements-document-map.md`, REPO-001 maps and explicit identifier citations. Do not assume a link that no document states.
7. Check the diagram rule in CLAUDE.md "Diagrams": Mermaid diagrams in `tech-stack.md` and `requirements-document-map.md`, `.mmd` files in `docs/diagrams`, and the SVG. Report missing counterparts. Do not render or modify them.
8. Note RAA tooling present at `raa-plugin/` as engineering-time tooling, not as part of the payroll product.
9. List observations and gaps, each with its evidence.

## 5. Output structure

A session-only Repository Inspection Report:

1. Summary, one or two sentences.
2. Repository context: HEAD, branch, working-tree status, file count.
3. Components by family, with paths.
4. Relationships, each with its source.
5. Observations, as findings in the format in section 6.
6. Gaps and items that could not be inspected.

## 6. Evidence and provenance requirements

Record each material finding with: finding ID (RI-nn, local to the report), description, repository path, file and line or governance record ID, supporting excerpt, inspection method, evidence classification, confidence, severity, implication, and recommended next action.

Evidence classification: C confirmed, W working baseline, A assumption, G information gap, D decision requiring approval, P proposed interpretation. Never promote A, G or P to C. Quote only text actually read, and cite a line number only after reading that line. Do not invent evidence, hashes, line numbers or records.

## 7. Safety and governance boundaries

- Read-only. Do not create, edit, move or delete any file.
- Permitted commands are read-only: `git status`, `git log`, `git rev-parse`, `git ls-files`, `git show`, file reads and searches.
- No Git staging, commits, resets, cleanups or remote operations.
- Do not install dependencies, run scripts, create Hooks, or install, enable or package Plugins.
- Do not change Claude Code settings, permissions or operating mode, and do not bypass or modify company-managed controls.
- Do not create, register, approve or change the status of any PCR. Recommend one only (RAA-D6).
- The report stays in the session (RAA-D5, HRD-019).

## 8. Limitations and human review

- File classification that is ambiguous goes to a person.
- Relationships not stated in any document are reported as gaps, not as findings.
- The inspector cannot confirm that rendered diagrams are correct.
- Large documents may be sampled. State when a file was sampled rather than read in full.

## 9. References

- CLAUDE.md: "What this repository is", "Source of truth", "Diagrams", "Git", "Writing style".
- GOV-001: HRD-002 (least privilege), HRD-003 (operating mode), HRD-010 (RAA-D1 to RAA-D6), HRD-012 (GOV-001 is the single scope authority), HRD-013, HRD-014, HRD-015 to HRD-019. GOV-001 holds the authoritative scope. This Skill does not restate it.
- CLAUDE.md has no harness governance section. This is a recorded limitation (RAA-D4).
