"""Decisions and compliance override audit records (both insert-only)."""

from typing import Any

from onboardx.repositories.base import Repository, dumps, loads


def _shape(row: dict[str, Any]) -> dict[str, Any]:
    row["reason_codes"] = loads(row.pop("reason_codes_json")) or []
    return row


class DecisionRepository(Repository):
    def insert(
        self, case_id: str, outcome: str, reason_codes: list[str], rule_version: str | None, actor: str, at: str
    ) -> int:
        return self._insert(
            "INSERT INTO decisions (case_id, outcome, reason_codes_json, rule_version, actor, decided_at)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (case_id, outcome, dumps(list(reason_codes)), rule_version, actor, at),
        )

    def latest(self, case_id: str) -> dict[str, Any] | None:
        row = self._one("SELECT * FROM decisions WHERE case_id = ? ORDER BY id DESC LIMIT 1", (case_id,))
        return _shape(row) if row else None

    def list_all(self) -> list[dict[str, Any]]:
        return [_shape(r) for r in self._all("SELECT * FROM decisions ORDER BY id")]


class OverrideRepository(Repository):
    def insert(
        self,
        case_id: str,
        actor: str,
        decision: str,
        from_state: str,
        to_state: str,
        reason_code: str,
        comment: str,
        at: str,
    ) -> int:
        return self._insert(
            "INSERT INTO overrides (case_id, actor, decision, from_state, to_state, reason_code, comment, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (case_id, actor, decision, from_state, to_state, reason_code, comment, at),
        )

    def list_for_case(self, case_id: str) -> list[dict[str, Any]]:
        return self._all("SELECT * FROM overrides WHERE case_id = ? ORDER BY id", (case_id,))
