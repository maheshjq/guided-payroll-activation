"""Who is acting. Services receive an Actor, never a token (NFR-04)."""

from dataclasses import dataclass
from enum import StrEnum


class Role(StrEnum):
    PROSPECT = "PROSPECT"
    KYC_ANALYST = "KYC_ANALYST"
    COMPLIANCE_OFFICER = "COMPLIANCE_OFFICER"
    ADMIN = "ADMIN"


STAFF_ROLES = (Role.KYC_ANALYST, Role.COMPLIANCE_OFFICER, Role.ADMIN)


@dataclass(frozen=True)
class Actor:
    username: str
    role: Role
    case_id: str | None = None  # set only for a prospect's case-scoped token

    @property
    def is_staff(self) -> bool:
        return self.role in STAFF_ROLES


SYSTEM_ACTOR = "system"  # actor name recorded on automatic decisions
