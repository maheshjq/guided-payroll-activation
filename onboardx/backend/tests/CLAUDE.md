# CLAUDE.md: tests/

- `unit/`: pure domain tests (risk scores, matching, checklist, classifier, transitions).
- `architecture/`: NFR-08 rules as tests: published rules immutable, approved case unmodifiable, band change needs an override record, append-only triggers, migration checksum, layering, no float in domain.
- `ac/`: acceptance tests through the API with FastAPI TestClient on a fresh temporary database.

Name and tag every AC test: `def test_ac06_2_medium_boundary` with `@pytest.mark.ac("AC-06")`. Hook `ac-tag-check.sh` warns on untagged files in `ac/`. Compute expectations from specs with the skills, never from the code under test. Synthetic data only.
