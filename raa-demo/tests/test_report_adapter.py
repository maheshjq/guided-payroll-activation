"""Report adapter rules M-1 to M-9 (GOV-001 HRD-017, AUTH-008).

SYNTHETIC DATA ONLY: the report below is invented and is not assurance data.
Assertions on the real report compare shapes and booleans only.
"""

import hashlib

import pytest

from adapter import report_adapter as ra
from conftest import VIEWS

SYNTHETIC = "\n".join([
    "# Synthetic Report",
    "",
    "## Document control",
    "",
    "- Task: SYNTH-TASK.",
    "- Date: SYNTH-DATE",
    "- Status: DRAFTX. More text.",
    "",
    "## 4. Individual results for T0-01 through T5-09",
    "",
    "T1, Synthetic Skill:",
    "",
    "- T1-01. Objective: synthetic objective. Status: not run.",
    "- T1-02, Other Skill. Objective: second. Status: not run, because x. A note.",
    "",
    "## 7. Deviations from the execution plan, including their impact on evaluation",
    "",
    "Highest impact first:",
    "",
    "1. First deviation.",
    "2. Second deviation.",
    "",
    "## 11. Stage 3",
    "",
    "Stage 3 is synthetic. More.",
]) + "\n"


@pytest.fixture
def synthetic(tmp_path, monkeypatch):
    rel = "synthetic.md"
    (tmp_path / rel).write_bytes(SYNTHETIC.replace("\n", "\r\n").encode("utf-8"))
    digest = hashlib.sha256(SYNTHETIC.encode("utf-8")).hexdigest()
    monkeypatch.setattr(ra, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(ra, "_REPORTS", {"S2": (rel, digest, "# Synthetic Report")})
    return tmp_path / rel


def test_crlf_is_normalised_before_the_hash_check(synthetic):
    payload, _ = ra.load_payload("overview")
    assert payload["overview.document_status"] == "DRAFTX"
    assert payload["overview.report_status"] == {
        "task": "SYNTH-TASK.", "date": "SYNTH-DATE", "status": "DRAFTX. More text."}


def test_test_cases_take_the_group_skill_and_split_the_note(synthetic):
    payload, _ = ra.load_payload("findings")
    table = payload["findings.test_cases"]
    assert table["columns"] == ["Test", "Skill", "Objective", "Status", "Note"]
    assert table["rows"] == [
        ["T1-01", "Synthetic Skill", "synthetic objective", "not run", None],
        ["T1-02", "Other Skill", "second", "not run, because x", "A note."],
    ]


def test_numbered_deviations_and_status_token(synthetic):
    gov, _ = ra.load_payload("governance")
    assert gov["governance.deviations"]["rows"] == [["1", "First deviation."], ["2", "Second deviation."]]
    rec, _ = ra.load_payload("recommendations")
    assert rec["recommendations.outcome_context"] == "Stage 3 is synthetic"


def test_missing_sections_are_null_with_key_diagnostics(synthetic):
    payload, diagnostics = ra.load_payload("overview")
    assert payload["overview.summary"] is None
    assert "overview.summary: unavailable" in diagnostics


def test_hash_mismatch_fails_closed(synthetic):
    synthetic.write_bytes(b"# Synthetic Report\ntampered\n")
    for view in VIEWS:
        payload, diagnostics = ra.load_payload(view)
        assert all(v is None for v in payload.values())
        assert diagnostics[0] == "synthetic.md: integrity mismatch"


def test_unknown_view():
    assert ra.load_payload("other") == ({}, ["unknown view"])


@pytest.mark.parametrize("view", VIEWS)
def test_real_report_maps_every_key(view):
    payload, diagnostics = ra.load_payload(view)
    assert diagnostics == []
    assert all(v is not None for v in payload.values())
