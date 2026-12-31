---
description: Draft a new risk rule version (copy of the active one) with changed points or thresholds, and the tests that prove AC-06.6.
argument-hint: <name, for example RISK-v2> <change description>
allowed-tools: Read, Grep, Glob, Write, Edit, Bash(python -m pytest:*)
---

Create rule version `$ARGUMENTS`.

1. Read `specs/classification_spec.md`. A rule change is a spec change first: if the new version is meant to be seeded, propose the spec edit and stop for approval.
2. For a runtime draft, describe the API calls: POST /api/admin/rule-versions `{"name"}`, PUT with integer `low_max`, `medium_max`, `points`, then POST publish.
3. For a seeded version, add a new numbered migration in `backend/migrations/` that inserts the version as PUBLISHED. Never edit an existing migration or UPDATE a published row.
4. Check all values are integers and low_max < medium_max.
5. Add tests tagged AC-06: a new case uses the new version; an earlier case keeps its recorded version; editing the published version returns 409 RULE_VERSION_IMMUTABLE. Compute expectations with the `risk-classifier` skill.
