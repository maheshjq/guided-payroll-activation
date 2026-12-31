"""Shared fixtures: a fresh temporary database per test."""

import pytest

from onboardx.infra.db import connect
from onboardx.infra.migrations import apply_migrations
from onboardx.repositories import Repositories

AT = "2026-06-01T10:00:00Z"


@pytest.fixture
def conn(tmp_path):
    connection = connect(tmp_path / "onboardx-test.db")
    apply_migrations(connection)
    yield connection
    connection.close()


@pytest.fixture
def repos(conn):
    return Repositories(conn)


@pytest.fixture
def make_case(repos):
    """Create a bare INITIATED SAVINGS case directly through the repositories."""

    def _make(full_name="Test Prospect", product="SAVINGS"):
        version = repos.checklists.current_version(product)
        case_id = repos.cases.create(
            product=product,
            checklist_version_id=version["id"],
            full_name=full_name,
            email="prospect@example.test",
            phone="+919800000001",
            date_of_birth="1996-01-15",
            income_band="3L_TO_10L",
            occupation_category="SALARIED",
            geography="DOMESTIC_METRO",
            at=AT,
        )
        return case_id

    return _make
