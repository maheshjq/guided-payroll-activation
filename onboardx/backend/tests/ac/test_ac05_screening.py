"""AC-05 AML and PEP screening."""

import sqlite3

import pytest


@pytest.mark.ac("AC-05")
def test_ac05_1_exact_sanctions_hit_goes_to_manual_review(api):
    case = api.submitted(full_name="Viktor Andrel Kasimov")["case"]
    assert case["screening"]["hits"] == [{"entry_id": "WL-0001", "list_type": "SANCTIONS", "rule": "SCR-EXACT-v1"}]
    assert case["state"] == "MANUAL_REVIEW"
    assert "AML_WATCHLIST_HIT" in case["decision"]["reason_codes"]
    assert api.count("SELECT COUNT(*) FROM screening_results") == 1


@pytest.mark.ac("AC-05")
def test_ac05_2_token_set_pep_hit(api):
    case = api.submitted(full_name="Dr. Maria Lucia Fenwright")["case"]
    assert case["screening"]["hits"] == [{"entry_id": "WL-0002", "list_type": "PEP", "rule": "SCR-TOKENSET-v1"}]
    assert "PEP_MATCH" in case["decision"]["reason_codes"]


@pytest.mark.ac("AC-05")
def test_ac05_3_missing_token_is_no_hit(api):
    case = api.submitted(full_name="Maria Fenwright")["case"]
    assert case["screening"]["hits"] == []
    assert case["state"] == "CLASSIFIED"


@pytest.mark.ac("AC-05")
def test_ac05_4_screening_record_cannot_be_updated_or_deleted(api):
    api.submitted(full_name="Viktor Andrel Kasimov")
    with api.db() as conn:
        with pytest.raises(sqlite3.DatabaseError):
            conn.execute("UPDATE screening_results SET hits_json = '[]'")
        with pytest.raises(sqlite3.DatabaseError):
            conn.execute("DELETE FROM screening_results")
    assert api.count("SELECT COUNT(*) FROM screening_results WHERE hits_json != '[]'") == 1
