"""Ports the services depend on; infra provides the implementations (dependency inversion)."""

from collections.abc import Callable
from datetime import datetime
from typing import Protocol

Clock = Callable[[], datetime]


class Security(Protocol):
    def hash_password(self, password: str) -> str: ...

    def verify_password(self, password: str, stored: str) -> bool: ...

    def new_token(self) -> str: ...

    def token_digest(self, token: str) -> str: ...
