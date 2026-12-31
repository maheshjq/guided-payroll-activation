"""SQLite repositories. Append-only tables have insert-only repositories (NFR-02)."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

from onboardx.repositories import (
    accounts,
    cases,
    decisions,
    documents,
    notifications,
    reference,
    risk,
    rules,
    screening,
    timeline,
    users,
)


class Repositories:
    """All repositories bound to one connection, with a re-entrant transaction scope."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn
        self._depth = 0
        self.users = users.UserRepository(conn)
        self.cases = cases.CaseRepository(conn)
        self.documents = documents.DocumentRepository(conn)
        self.reviews = documents.DocumentReviewRepository(conn)
        self.screenings = screening.ScreeningRepository(conn)
        self.risk = risk.RiskClassificationRepository(conn)
        self.band_overrides = risk.BandOverrideRepository(conn)
        self.decisions = decisions.DecisionRepository(conn)
        self.overrides = decisions.OverrideRepository(conn)
        self.accounts = accounts.AccountRepository(conn)
        self.notifications = notifications.NotificationRepository(conn)
        self.timeline = timeline.TimelineRepository(conn)
        self.queries = timeline.QueryRepository(conn)
        self.rules = rules.RuleVersionRepository(conn)
        self.checklists = reference.ChecklistRepository(conn)
        self.watchlist = reference.WatchlistRepository(conn)

    @contextmanager
    def transaction(self) -> Iterator[None]:
        if self._depth:
            self._depth += 1
            try:
                yield
            finally:
                self._depth -= 1
            return
        self.conn.execute("BEGIN IMMEDIATE")
        self._depth = 1
        try:
            yield
        except BaseException:
            self.conn.execute("ROLLBACK")
            raise
        else:
            self.conn.execute("COMMIT")
        finally:
            self._depth = 0


__all__ = ["Repositories"]
