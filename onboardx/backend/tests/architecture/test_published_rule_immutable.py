"""NFR-08: a published rule version cannot be mutated, by repository or by SQL."""

import sqlite3

import pytest

from onboardx.domain.errors import PublishedRuleImmutableError

AT = "2026-06-01T10:00:00Z"


@pytest.mark.ac("AC-06")
def test_ac06_5_repository_refuses_to_update_published_version(repos):
    before = repos.rules.get("RISK-v1")
    with pytest.raises(PublishedRuleImmutableError):
        repos.rules.update_draft("RISK-v1", 99, 120, before["points"])
    assert repos.rules.get("RISK-v1") == before


def test_arch_sql_trigger_blocks_update_and_delete_of_published_version(conn):
    with pytest.raises(sqlite3.DatabaseError, match="RULE_VERSION_IMMUTABLE"):
        conn.execute("UPDATE rule_versions SET low_max = 1 WHERE version_id = 'RISK-v1'")
    with pytest.raises(sqlite3.DatabaseError, match="RULE_VERSION_IMMUTABLE"):
        conn.execute("DELETE FROM rule_versions WHERE version_id = 'RISK-v1'")


def test_draft_is_editable_until_published(repos):
    active = repos.rules.active()
    version_id = repos.rules.create_draft("tighter", active["low_max"], active["medium_max"], active["points"], AT)
    assert version_id == "RISK-v2"
    repos.rules.update_draft(version_id, 25, 50, active["points"])
    assert repos.rules.get(version_id)["low_max"] == 25
    repos.rules.publish(version_id, AT)
    assert repos.rules.active()["version_id"] == "RISK-v2"
    with pytest.raises(PublishedRuleImmutableError):
        repos.rules.update_draft(version_id, 20, 50, active["points"])
    with pytest.raises(PublishedRuleImmutableError):
        repos.rules.publish(version_id, AT)
