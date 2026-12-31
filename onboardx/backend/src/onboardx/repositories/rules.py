"""Risk rule versions. Drafts are editable; the repository refuses to change a PUBLISHED version."""

import sqlite3
from typing import Any

from onboardx.domain.errors import NotFoundError, PublishedRuleImmutableError
from onboardx.domain.risk_rules import PUBLISHED, RuleVersion
from onboardx.repositories.base import Repository, dumps, loads


def _shape(row: dict[str, Any]) -> dict[str, Any]:
    row["points"] = loads(row.pop("points_json"))
    return row


def to_rule(row: dict[str, Any]) -> RuleVersion:
    return RuleVersion(
        row["version_id"], row["name"], row["status"], row["low_max"], row["medium_max"], row["points"],
        row["published_at"],
    )


class RuleVersionRepository(Repository):
    def list(self) -> list[dict[str, Any]]:
        return [_shape(r) for r in self._all("SELECT * FROM rule_versions ORDER BY created_at, rowid")]

    def get(self, version_id: str) -> dict[str, Any] | None:
        row = self._one("SELECT * FROM rule_versions WHERE version_id = ?", (version_id,))
        return _shape(row) if row else None

    def active(self) -> dict[str, Any]:
        row = self._one(
            "SELECT * FROM rule_versions WHERE status = 'PUBLISHED' ORDER BY published_at DESC, rowid DESC LIMIT 1"
        )
        if row is None:
            raise NotFoundError("No published rule version")
        return _shape(row)

    def create_draft(self, name: str, low_max: int, medium_max: int, points: Any, at: str) -> str:
        count = self.conn.execute("SELECT COUNT(*) FROM rule_versions").fetchone()[0]
        version_id = f"RISK-v{count + 1}"
        self._insert(
            "INSERT INTO rule_versions (version_id, name, status, low_max, medium_max, points_json, created_at)"
            " VALUES (?, ?, 'DRAFT', ?, ?, ?, ?)",
            (version_id, name, low_max, medium_max, dumps(points), at),
        )
        return version_id

    def _require_draft(self, version_id: str) -> None:
        row = self.get(version_id)
        if row is None:
            raise NotFoundError(f"Rule version {version_id} not found")
        if row["status"] == PUBLISHED:
            raise PublishedRuleImmutableError(
                f"Rule version {version_id} is published and cannot be changed", {"version_id": version_id}
            )

    def _guarded(self, sql: str, params: tuple[Any, ...], version_id: str) -> None:
        try:
            self.conn.execute(sql, params)
        except sqlite3.DatabaseError as exc:  # the trigger is the last line of defence
            if "RULE_VERSION_IMMUTABLE" in str(exc):
                raise PublishedRuleImmutableError(f"Rule version {version_id} is published") from exc
            raise

    def update_draft(self, version_id: str, low_max: int, medium_max: int, points: Any) -> None:
        self._require_draft(version_id)
        self._guarded(
            "UPDATE rule_versions SET low_max = ?, medium_max = ?, points_json = ? WHERE version_id = ?",
            (low_max, medium_max, dumps(points), version_id),
            version_id,
        )

    def publish(self, version_id: str, at: str) -> None:
        self._require_draft(version_id)
        self._guarded(
            "UPDATE rule_versions SET status = 'PUBLISHED', published_at = ? WHERE version_id = ?",
            (at, version_id),
            version_id,
        )
