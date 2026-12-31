"""Onboarding cases and prospect tokens. State and band changes are guarded by SQL triggers."""

import sqlite3
from collections.abc import Iterable
from typing import Any

from onboardx.domain.errors import CaseImmutableError, InvalidOnboardingStateException
from onboardx.domain.lifecycle import is_terminal
from onboardx.repositories.base import Repository


class CaseRepository(Repository):
    def create(
        self,
        *,
        product: str,
        checklist_version_id: int,
        full_name: str,
        email: str,
        phone: str,
        date_of_birth: str,
        income_band: str,
        occupation_category: str,
        geography: str,
        at: str,
    ) -> str:
        seq = self.conn.execute("SELECT COALESCE(MAX(seq), 0) + 1 FROM cases").fetchone()[0]
        case_id = f"OBX-{seq:06d}"
        self._insert(
            "INSERT INTO cases (case_id, seq, product, checklist_version_id, state, full_name, email, phone,"
            " date_of_birth, income_band, occupation_category, geography, created_at, updated_at)"
            " VALUES (?, ?, ?, ?, 'INITIATED', ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (case_id, seq, product, checklist_version_id, full_name, email, phone, date_of_birth,
             income_band, occupation_category, geography, at, at),
        )
        return case_id

    def get(self, case_id: str) -> dict[str, Any] | None:
        return self._one("SELECT * FROM cases WHERE case_id = ?", (case_id,))

    def list_all(self) -> list[dict[str, Any]]:
        return self._all("SELECT case_id, product, state, created_at FROM cases ORDER BY seq")

    def list_in_states(self, states: Iterable[str]) -> list[dict[str, Any]]:
        wanted = list(states)
        marks = ", ".join("?" for _ in wanted)
        return self._all(
            f"SELECT case_id, product, state, created_at FROM cases WHERE state IN ({marks}) ORDER BY seq",
            tuple(wanted),
        )

    def update_state(self, case_id: str, state: str, at: str) -> None:
        current = self.get(case_id)
        if current is not None and is_terminal(current["state"]):
            raise CaseImmutableError(f"Case {case_id} is {current['state']} and cannot be modified")
        try:
            self.conn.execute(
                "UPDATE cases SET state = ?, updated_at = ? WHERE case_id = ?", (state, at, case_id)
            )
        except sqlite3.DatabaseError as exc:
            if "INVALID_ONBOARDING_STATE" in str(exc):
                raise InvalidOnboardingStateException(
                    f"Transition {current and current['state']} -> {state} is not allowed",
                    {"from": current and current["state"], "to": state},
                ) from exc
            raise

    def set_risk_band(self, case_id: str, band: str, at: str) -> None:
        """Guarded by triggers: the band must match the classification or the latest override."""
        self.conn.execute("UPDATE cases SET risk_band = ?, updated_at = ? WHERE case_id = ?", (band, at, case_id))

    def add_token(self, token_digest: str, case_id: str, at: str) -> None:
        self._insert(
            "INSERT INTO prospect_tokens (token_digest, case_id, created_at) VALUES (?, ?, ?)",
            (token_digest, case_id, at),
        )

    def case_for_token(self, token_digest: str) -> str | None:
        row = self._one("SELECT case_id FROM prospect_tokens WHERE token_digest = ?", (token_digest,))
        return row["case_id"] if row else None
