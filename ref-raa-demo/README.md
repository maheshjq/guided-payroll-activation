# AI-Native Customer Onboarding Application

| Attribute | Value |
|---|---|
| Industry | Banking and Financial Services |
| Business domain | Customer Onboarding |
| Initial customer segment | Individual retail banking customers (**provisional assumption** — see ASM-001) |
| Engineering approach | Business-first, model-driven, AI-native engineering |
| Jurisdiction | Sri Lanka (primary regulator CBSL; obligations pending identification, see OQ-002; HRD-002) |
| Institution model | Generic licensed banking institution; no specific bank selected (CON-001) |
| Licence category | **Unresolved**: Licensed Commercial Bank (LCB) or Licensed Specialised Bank (LSB) (OQ-017) |
| Current phase | Task 04 — Enterprise and Solution Architecture (DRAFT deliverables in `docs/solution/`; Task 01 to Task 03 accepted as working baselines, Task 03 closed for course progression; see `docs/governance/GOV-001` HRD-016, HRD-017) |
| Document status | DRAFT |

## 1. Purpose

This project establishes a business-driven foundation for a customer onboarding application that combines:

- structured, governed workflows;
- deterministic business rules and bank policies;
- AI-powered interpretation and decision **support**;
- human oversight and accountable approval;
- auditable, governed execution.

The project is a **new, independent** initiative. It does not reuse, reference or modify artifacts from any earlier project.

## 2. Repository structure

```text
ai-native-customer-onboarding-banking/        (project root)
├── README.md                                   this file
├── CLAUDE.md                                   agent instructions (binding rules for AI agents)
├── .gitattributes                              line-ending policy
├── docs/
│   ├── business/
│   │   ├── BIZ-001-business-context-and-problem-statement.md
│   │   ├── BIZ-002-business-case-and-value-model.md
│   │   ├── BIZ-003-stakeholder-register.yaml
│   │   ├── BIZ-004-business-objectives-and-kpi-catalogue.yaml
│   │   ├── BIZ-005-assumptions-constraints-and-risks.yaml
│   │   ├── BIZ-006-customer-onboarding-journey.md
│   │   ├── BIZ-007-ai-opportunity-assessment.yaml
│   │   └── BIZ-008-scope-and-boundaries.yaml
│   ├── architecture/                         Task 02
│   │   ├── ARC-001-business-architecture-blueprint.md
│   │   ├── ARC-002-business-capability-map.yaml
│   │   ├── ARC-003-customer-onboarding-value-stream.yaml
│   │   ├── ARC-004-capability-ownership-and-accountability.yaml
│   │   ├── ARC-005-capability-relationships-and-dependencies.yaml
│   │   ├── ARC-006-capability-traceability-matrix.md
│   │   ├── ARC-007-architecture-layer-separation.yaml
│   │   └── ARC-008-task-02-assumptions-decisions-and-risks.yaml
│   ├── operations/                           Task 03
│   │   ├── OPS-001-operational-blueprint.md
│   │   ├── OPS-002-operational-process-model.yaml
│   │   ├── OPS-003-exception-and-review-pathways.yaml
│   │   ├── OPS-004-business-requirements.yaml
│   │   ├── OPS-005-business-rules.yaml
│   │   ├── OPS-006-business-decision-model.yaml
│   │   ├── OPS-007-operational-controls.yaml
│   │   ├── OPS-008-task-03-traceability-matrix.md
│   │   └── OPS-009-task-03-register.yaml
│   ├── solution/                             Task 04
│   │   ├── SAD-001-architecture-requirements-assessment.md
│   │   ├── SAD-002-enterprise-architecture-view.md
│   │   ├── SAD-003-solution-architecture-blueprint.md
│   │   ├── SAD-004-logical-building-block-catalogue.yaml
│   │   ├── SAD-005-integration-architecture-view.md
│   │   ├── SAD-006-integration-inventory.yaml
│   │   └── SAD-007-task-04-register.yaml
│   ├── repository/                           Task 07
│   │   ├── REP-001-repository-map.md
│   │   └── REP-002-repository-path-inventory.yaml
│   ├── governance/
│   │   ├── GOV-001-decision-and-baseline-log.yaml
│   │   └── GOV-002-proposed-change-register.yaml
│   └── diagrams/
│       ├── current-state-journey.mmd
│       ├── current-state-journey.svg
│       ├── proposed-future-state-journey.mmd
│       ├── proposed-future-state-journey.svg
│       ├── business-capability-map.mmd                (Task 02)
│       ├── business-capability-map.svg                (Task 02)
│       ├── onboarding-value-stream.mmd                (Task 02)
│       ├── onboarding-value-stream.svg                (Task 02)
│       ├── capability-dependency-map.mmd              (Task 02)
│       ├── capability-dependency-map.svg              (Task 02)
│       ├── business-architecture-blueprint.mmd        (Task 02)
│       └── business-architecture-blueprint.svg        (Task 02)
├── raa-demo/                                   bounded engineering-time RAA Generative UI demonstration; not runtime application code; see CLAUDE.md §10
│   └── README.md                               classification note (HRD-043, AUTH-056)
├── tools/                                      engineering-time tools only (not runtime code)
│   └── task-02/
│       ├── build_task02.py                     Task 02 generator
│       └── templates/
│           └── ARC-001.template.md             ARC-001 template
└── validation/
    ├── task-01-validation-report.md
    ├── task-01-completion-record.md
    ├── task-02-validation-report.md
    ├── task-02-completion-record.md
    ├── task-03-validation-report.md
    ├── task-04-validation-report.md
    └── task-07-reconnaissance-report.md
```

Changes to Task 01 artifacts are made only through the proposed change register (`docs/governance/GOV-002`).

## 3. Artifact status model

Generating an artifact does **not** mean it is approved.

| Status | Meaning |
|---|---|
| DRAFT | Created; not yet reviewed by an accountable human reviewer. |
| UNDER_REVIEW | Submitted to a named reviewer; review in progress. |
| VALIDATED | Content confirmed as accurate by the named business, domain or compliance reviewer. |
| APPROVED | Formally approved by the designated decision authority. |
| PENDING_EXTERNAL_CONFIRMATION | Depends on confirmation from a party outside the project team (e.g. compliance, legal, regulator, data owner). |

Automated technical checks (YAML syntax, identifier consistency, traceability) are recorded in `validation/task-01-validation-report.md`. Passing them does **not** change an artifact's status to VALIDATED.

## 4. Knowledge classification

Every statement in the business artifacts is classified as one of the following:

| Tag | Meaning |
|---|---|
| `CONFIRMED_DECISION` | A decision given in the project brief. |
| `ASSUMPTION` | Taken as true for planning; must be validated (ASM-xxx). |
| `HYPOTHESIS` | A testable belief about the problem or its causes (HYP-xxx). |
| `ILLUSTRATIVE` | An example of common industry practice; **not** a statement about any specific bank. |
| `OPEN_QUESTION` / `OPEN_DECISION` | Unresolved (OQ-xxx / DEC-xxx). |

## 5. Identifier conventions

| Prefix | Item | Authoritative source |
|---|---|---|
| BP-nnn | Business problem | BIZ-001 (mapped in BIZ-004) |
| HYP-nnn | Root-cause / value hypothesis | BIZ-005 |
| BO-nnn | Business objective | BIZ-004 |
| KPI-nnn | Key performance indicator | BIZ-004 |
| STK-nnn | Stakeholder | BIZ-003 |
| CAP-nnn | Business capability (**provisional reference only**; detailed modelling is Task 02) | BIZ-008 |
| JS-nn | Journey stage | BIZ-006 |
| AI-nnn | AI opportunity | BIZ-007 |
| ACT-nn | Onboarding activity approach assessment | BIZ-007 |
| BEN-nnn | Expected benefit | BIZ-002 |
| ASM / CON / RSK / DEP / DEC / OQ -nnn | Assumption / constraint / risk / dependency / open decision / open question | BIZ-005 |
| SCP-IN / SCP-OUT -nnn | In-scope / out-of-scope item | BIZ-008 |
| AIB-nnn | AI and automation boundary rule | BIZ-008 |
| BC-nn / BC-nn.nn | Business capability, L1 / L2 (Task 02; supersedes CAP-nnn via crosswalk) | ARC-002 |
| XC-nn | External (enterprise or third-party) capability consumed by onboarding | ARC-002 |
| VS-nn | Value stream stage | ARC-003 |
| DR-nn | Decision right (accountable human decision) | ARC-004 |
| REL-nnn / INF-nn | Capability relationship / business information concept | ARC-005 |
| PRC-nn / SOL-nn | Operational process / solution capability candidate | ARC-007 |
| ASM / DEC / OQ / RSK -1nn | Items raised in Task 02 (1xx range avoids collision with BIZ-005) | ARC-008 |
| HRD-nnn / AUTH-nnn / PCR-nnn | Human review decision / authorisation / proposed change | GOV-001, GOV-002 |
| OPS-nnn | Task 03 operational document (registered under PCR-034; approved structure HRD-012) | `docs/operations/` |
| REQ-nnn / BR-nnn / BD-nn / CTL-nnn | Business requirement / business rule / business decision / operational control (Task 03) | OPS-004 / OPS-005 / OPS-006 / OPS-007 |
| TASM / TDEC / TOQ / TRSK -nnn | Task 03 assumption / decision for human review / open question / risk | OPS-009 |
| Enn / Hnn / Pn / RT-n | Exception / human-review pathway / special pathway / referral type (keys within OPS-003, e.g. E14, H09, P4, RT-1) | OPS-003 |
| SAD-nnn | Task 04 solution architecture document | `docs/solution/` |
| LBB-nn / LY-n | Logical building block / logical layer (logical, technology-neutral) | SAD-004 (described in SAD-003) |
| DP-n / FS-nn | Solution design principle / solution failure scenario | SAD-003 |
| VP-nn | Architecture variation point (sub-variants carry a letter suffix, e.g. VP-05b) | SAD-007 (described in SAD-003) |
| IP-n / IF-nn | Integration principle / integration failure scenario | SAD-005 |
| IRK-nn | Integration risk | SAD-007 (described in SAD-005) |
| AD-n / EG-n | Task 04 decision reference / information-gap reference. Each points to the owning DEC, OQ, DEP or TDEC item and does not replace it. | SAD-007 (raised in SAD-001, SAD-002) |
| REP-nnn | Task 07 repository architecture and repository map document | `docs/repository/` |

Document-local labels are numbered within one document only and are not repository-wide identifiers: review and reconciliation labels such as QR-nn (SAD-003), IQ-nn, F-nn, CL-nn and TC-nn (SAD-005); the Part 4 finding keys C-nn, K-nn, Q-nn, D-nn and G-nn (OPS-009); and N-nn (Part 7 findings, GOV-001 HRD-015). Prefixes registered by PCR-034 keep the values first used in the working analyses.

## 6. Traceability chain

```text
Business Problem (BP) → Business Objective (BO) → KPI
                      → Capability (CAP, provisional) → AI Opportunity (AI) → Benefit (BEN) → Business Value
Risk (RSK) → Control / Mitigation      Assumption (ASM) → Validation status
```

## 7. Engineering boundaries for Task 01

Task 01 produces business artifacts only. It contains no application source code, APIs, database schemas, AI agents, model gateways or detailed technical architecture. Task 02 does not start until a human explicitly approves it.

## 8. How to read this project

1. Start with **BIZ-001** for the context, problem, intent and value proposition.
2. Read **BIZ-006** for the onboarding journey and its diagrams.
3. Read **BIZ-007** and **BIZ-008** for the AI assessment and the automation boundaries.
4. Read **BIZ-002** for the consolidated business case and value methodology.
5. Use **BIZ-003/004/005** as structured registers.
6. Read **validation/** for the validation evidence and open items.
7. For Task 02, start with **ARC-001** (blueprint), then ARC-002 (capability map) and ARC-006 (traceability).

### 8.1 Regenerating the Task 02 derived artifacts

The Task 02 generator is an engineering-time tool, not runtime code (GOV-001 HRD-010; GOV-002 PCR-033).

- **Generator:** `tools/task-02/build_task02.py`. **Template:** `tools/task-02/templates/ARC-001.template.md`.
- **Dependencies:** Python 3 and PyYAML. Observed environment: Python 3.13.2 and PyYAML 6.0.2.
- **Arguments:** the repository root to read and write, then the template path.
- **Invocation:** in the inspected environment, use `python -B -E -P tools/task-02/build_task02.py <repository copy> tools/task-02/templates/ARC-001.template.md`. Isolated mode (`-I`) does not work there, because PyYAML is installed in the user site-packages.
- **It overwrites five files** under the root it is given: `docs/diagrams/business-capability-map.mmd`, `docs/diagrams/onboarding-value-stream.mmd`, `docs/diagrams/capability-dependency-map.mmd`, `docs/architecture/ARC-006-capability-traceability-matrix.md` and `docs/architecture/ARC-001-business-architecture-blueprint.md`.
- **Run it only against a disposable copy of the repository**, never against the working repository.
- **Compare the outputs** with the repository files before any approved file is transferred into the working repository.
- **SVG rendering is a separate step**, using Mermaid CLI 12.0.0. The generator does not render SVGs.
- **Run the Task 01 and Task 02 validators** after approved changes have been applied.
