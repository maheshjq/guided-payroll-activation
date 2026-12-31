"""Stubbed accounts. One per case, enforced by a unique constraint."""

from typing import Any

from onboardx.repositories.base import Repository


class AccountRepository(Repository):
    def create(self, case_id: str, product: str, at: str) -> str:
        seq = self.conn.execute("SELECT COALESCE(MAX(seq), 0) + 1 FROM accounts").fetchone()[0]
        number = f"OBXA{seq:010d}"
        self._insert(
            "INSERT INTO accounts (account_number, seq, case_id, product, created_at) VALUES (?, ?, ?, ?, ?)",
            (number, seq, case_id, product, at),
        )
        return number

    def get_for_case(self, case_id: str) -> dict[str, Any] | None:
        return self._one("SELECT account_number, product, created_at FROM accounts WHERE case_id = ?", (case_id,))
