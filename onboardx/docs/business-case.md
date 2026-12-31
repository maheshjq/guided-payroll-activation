# OnboardX Business Case

Business case BC-AINE-019, Customer Onboarding and KYC Platform. All names, documents and figures in this repository are synthetic.

## Problem

A retail bank takes about seven days to open an account for a new customer. The prospect fills a paper or PDF form, posts or emails copies of identity and address documents, and waits. Branch staff re-key the details, check the documents by eye, run name screening by hand against sanctions and politically exposed person (PEP) lists, and pass borderline cases to compliance through email. Every hand-off adds a queue. Prospects drop out while they wait, and the bank cannot see where the time goes.

The bank wants a digital pipeline that opens a low-risk account in under one hour, while keeping a complete, tamper-evident record of every check and every human decision.

## Target users

| User | Need |
| :-- | :-- |
| Prospect (retail customer) | Apply online, know exactly which documents are needed, get immediate feedback on uploads, see progress, fix a rejected document without starting again |
| KYC analyst | One workbench of submitted documents, a fast verify or reject action with a reason, a way to ask the prospect a question |
| Compliance officer | A queue of only the cases that need judgement (screening hits, higher risk, unclear documents), with the evidence in one place and an audited override |
| Operations admin | Control of checklists, risk rules, watchlist and staff users without code changes, and reports that show where cases stall |

## Success metrics

| Metric | Target |
| :-- | :-- |
| Turnaround for a LOW-risk, no-hit case | Under 1 hour, from lead to account number (baseline about 7 days) |
| Straight-through rate | Share of cases approved without compliance review; tracked, target to be set from pilot data |
| Manual-review backlog age | Oldest case in MANUAL_REVIEW visible at all times; target to be agreed with compliance |
| Dropped leads | Leads still INITIATED after 72 hours, tracked weekly and reduced over time |
| Audit completeness | 100% of documents, screenings, decisions and overrides held as append-only records |

Targets other than the one-hour turnaround are placeholders until the bank agrees baselines.

## Domain rules

1. Each product (Savings, Current, NRE) has its own document checklist. A case cannot be submitted until every item is satisfied by a recognised document of an accepted type.
2. Document classification is a deterministic stub: known fixture files return canned results, anything else is flagged as unrecognised, and low-confidence results are flagged as ambiguous.
3. Every submitted case is screened against a watchlist of sanctions and PEP names. Any hit sends the case to a compliance officer, whatever its risk.
4. Risk is scored by a versioned rule engine from age, declared income band, occupation category and geography, using integer points and thresholds. Published rule versions never change; a new version is published instead, and each case records the version used.
5. A prospect under 18 is ineligible.
6. A LOW-risk case with no screening hit, no ambiguous document and every document verified by an analyst is approved automatically, and a stubbed account is created.
7. Only a compliance officer may override a decision or re-assign a risk band, and every override records who, what, why and when.
8. Documents, screening results, decisions and overrides are append-only. An approved case cannot be modified.
9. Personal data (names, contact details, PAN, Aadhaar, income, occupation) never appears in logs in plain text.
10. Each role sees only what it needs: a prospect sees only their own case.

## Value proposition

For the prospect, OnboardX turns a week of waiting into a guided session with instant document feedback and a visible timeline. For the bank, it removes re-keying and hand screening, sends only the cases that need judgement to compliance, and produces an audit trail that regulators can follow end to end. Rules, checklists and watchlists change through versioned data, not code releases, so policy changes are fast and traceable.

## Scope

In scope: lead capture, checklist-driven upload and re-upload, stubbed classification, rule-based AML and PEP screening, versioned risk classification, analyst workbench, compliance queue with override, stubbed account creation and notifications, admin console and reports.

Out of scope: real OCR, CKYC or e-KYC integration, video KYC and liveness, e-sign, real core-banking account creation, production deployment, secret management and multi-region operation.
