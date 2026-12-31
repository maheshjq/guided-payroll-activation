"""Demo seed scenarios and the classifier fixture files."""

from pathlib import Path

from onboardx.demo_seed import FIXTURES_DIR, seed
from onboardx.domain.classifier_stub import FIXTURES
from onboardx.infra.db import connect


def test_every_classifier_fixture_file_exists():
    assert Path(FIXTURES_DIR).is_dir()
    for name in FIXTURES:
        path = Path(FIXTURES_DIR) / name
        assert path.is_file(), name
        assert path.stat().st_size > 0


def test_demo_seed_creates_one_case_per_scenario(tmp_path):
    db = tmp_path / "demo.db"
    created = seed(db)
    assert set(created) == {"approved", "watchlist_review", "medium_risk", "initiated", "rejected"}
    conn = connect(db)
    request_close = conn.close
    states = {k: conn.execute("SELECT state, risk_band FROM cases WHERE case_id = ?", (v,)).fetchone()
              for k, v in created.items()}
    assert tuple(states["approved"]) == ("APPROVED", "LOW")
    assert states["watchlist_review"][0] == "MANUAL_REVIEW"
    assert tuple(states["medium_risk"]) == ("MANUAL_REVIEW", "MEDIUM")
    assert states["initiated"][0] == "INITIATED"
    assert states["rejected"][0] == "REJECTED"
    hits = conn.execute("SELECT hits_json FROM screening_results WHERE case_id = ?",
                        (created["watchlist_review"],)).fetchone()[0]
    assert "WL-" in hits
    assert conn.execute("SELECT COUNT(*) FROM accounts").fetchone()[0] == 1
    request_close()


def test_demo_seed_is_skipped_when_cases_exist(tmp_path):
    db = tmp_path / "demo.db"
    seed(db)
    assert seed(db) == {}
