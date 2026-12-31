"""Staff users and staff sessions."""

from typing import Any

from onboardx.repositories.base import Repository


class UserRepository(Repository):
    def get(self, username: str) -> dict[str, Any] | None:
        return self._one("SELECT * FROM users WHERE username = ?", (username,))

    def list(self) -> list[dict[str, Any]]:
        return self._all("SELECT username, role, created_at FROM users ORDER BY id")

    def create(self, username: str, password_hash: str, role: str, at: str) -> None:
        self._insert(
            "INSERT INTO users (username, password_hash, role, created_at) VALUES (?, ?, ?, ?)",
            (username, password_hash, role, at),
        )

    def create_session(self, token_digest: str, username: str, role: str, at: str) -> None:
        self._insert(
            "INSERT INTO staff_sessions (token_digest, username, role, created_at) VALUES (?, ?, ?, ?)",
            (token_digest, username, role, at),
        )

    def session_for(self, token_digest: str) -> dict[str, Any] | None:
        return self._one("SELECT username, role FROM staff_sessions WHERE token_digest = ?", (token_digest,))
