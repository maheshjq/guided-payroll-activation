"""Append-only migrations (NFR-05) and the seeded reference data."""

import sqlite3

import pytest

from onboardx.infra.db import connect
from onboardx.infra.migrations import MIGRATIONS_DIR, MigrationIntegrityError, apply_migrations


@pytest.fixture
def opened(tmp_path):
    connections = []

    def _open():
        conn = connect(tmp_path / "db.sqlite")
        connections.append(conn)
        return conn

    yield _open
    for conn in connections:
        conn.close()


def write(directory, name, sql):
    (directory / name).write_text(sql, encoding="utf-8")


def test_runner_applies_in_order_and_records_sha(tmp_path, opened):
    mig = tmp_path / "m"
    mig.mkdir()
    write(mig, "0002_b.sql", "INSERT INTO t VALUES (2);")
    write(mig, "0001_a.sql", "CREATE TABLE t (v INTEGER);")
    conn = opened()
    assert apply_migrations(conn, mig) == ["0001_a.sql", "0002_b.sql"]
    rows = conn.execute("SELECT filename, length(sha256) FROM schema_migrations ORDER BY filename").fetchall()
    assert [tuple(r) for r in rows] == [("0001_a.sql", 64), ("0002_b.sql", 64)]
    assert apply_migrations(conn, mig) == []


def test_arch_changed_applied_migration_fails_startup(tmp_path, opened):
    mig = tmp_path / "m"
    mig.mkdir()
    write(mig, "0001_a.sql", "CREATE TABLE t (v INTEGER);")
    conn = opened()
    apply_migrations(conn, mig)
    write(mig, "0001_a.sql", "CREATE TABLE t (v INTEGER, w INTEGER);")
    with pytest.raises(MigrationIntegrityError, match="0001_a.sql"):
        apply_migrations(conn, mig)


def test_missing_applied_migration_fails(tmp_path, opened):
    mig = tmp_path / "m"
    mig.mkdir()
    write(mig, "0001_a.sql", "CREATE TABLE t (v INTEGER);")
    conn = opened()
    apply_migrations(conn, mig)
    (mig / "0001_a.sql").unlink()
    with pytest.raises(MigrationIntegrityError):
        apply_migrations(conn, mig)


def test_schema_migrations_rows_are_append_only(tmp_path, opened):
    conn = opened()
    apply_migrations(conn, MIGRATIONS_DIR)
    with pytest.raises(sqlite3.DatabaseError):
        conn.execute("UPDATE schema_migrations SET sha256 = 'x'")
    with pytest.raises(sqlite3.DatabaseError):
        conn.execute("DELETE FROM schema_migrations")


def test_real_migrations_seed_spec_data(tmp_path, opened):
    conn = opened()
    applied = apply_migrations(conn, MIGRATIONS_DIR)
    assert len(applied) >= 5
    items = conn.execute(
        "SELECT v.product, group_concat(i.item, ',' ORDER BY i.position) FROM checklist_versions v "
        "JOIN checklist_items i ON i.checklist_version_id = v.id GROUP BY v.id ORDER BY v.product"
    ).fetchall()
    assert dict(tuple(r) for r in items) == {
        "CURRENT": "ID_PROOF,ADDRESS_PROOF,PHOTOGRAPH,BUSINESS_PROOF",
        "NRE": "ID_PROOF,ADDRESS_PROOF,PHOTOGRAPH,PASSPORT,OVERSEAS_ADDRESS_PROOF",
        "SAVINGS": "ID_PROOF,ADDRESS_PROOF,PHOTOGRAPH",
    }
    rule = conn.execute("SELECT version_id, status, low_max, medium_max FROM rule_versions").fetchall()
    assert [tuple(r) for r in rule] == [("RISK-v1", "PUBLISHED", 30, 55)]
    names = [r[0] for r in conn.execute("SELECT entry_id FROM watchlist_entries ORDER BY entry_id")]
    assert names == ["WL-0001", "WL-0002", "WL-0003", "WL-0004", "WL-0005"]
    users = {tuple(r) for r in conn.execute("SELECT username, role FROM users")}
    assert users == {("analyst", "KYC_ANALYST"), ("compliance", "COMPLIANCE_OFFICER"), ("admin", "ADMIN")}
