"""Product checklists, accepted document types and the satisfaction rule."""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum

from onboardx.domain.errors import ChecklistIncompleteError


class DocumentStatus(StrEnum):
    UPLOADED = "UPLOADED"
    VERIFIED = "VERIFIED"
    REJECTED = "REJECTED"


ACCEPTED_TYPES: dict[str, tuple[str, ...]] = {
    "ID_PROOF": ("PAN_CARD", "AADHAAR", "PASSPORT"),
    "ADDRESS_PROOF": ("AADHAAR", "UTILITY_BILL", "PASSPORT"),
    "PHOTOGRAPH": ("PHOTOGRAPH",),
    "BUSINESS_PROOF": ("BUSINESS_REGISTRATION",),
    "PASSPORT": ("PASSPORT",),
    "OVERSEAS_ADDRESS_PROOF": ("OVERSEAS_ADDRESS_PROOF", "UTILITY_BILL"),
}

CHECKLIST_ITEMS = tuple(ACCEPTED_TYPES)

# Version 1 of each product checklist; the database seed (0002) mirrors this.
DEFAULT_CHECKLISTS: dict[str, tuple[str, ...]] = {
    "SAVINGS": ("ID_PROOF", "ADDRESS_PROOF", "PHOTOGRAPH"),
    "CURRENT": ("ID_PROOF", "ADDRESS_PROOF", "PHOTOGRAPH", "BUSINESS_PROOF"),
    "NRE": ("ID_PROOF", "ADDRESS_PROOF", "PHOTOGRAPH", "PASSPORT", "OVERSEAS_ADDRESS_PROOF"),
}


@dataclass(frozen=True)
class DocumentSnapshot:
    """The facts about a checklist item's latest document that the rules need."""

    checklist_item: str
    document_type: str
    recognised: bool
    status: str
    flags: tuple[str, ...] = ()


def is_accepted(item: str, document_type: str) -> bool:
    return document_type in ACCEPTED_TYPES.get(item, ())


def item_satisfied(item: str, latest: DocumentSnapshot | None) -> bool:
    """Satisfied when the latest document is recognised, accepted and not REJECTED."""
    if latest is None:
        return False
    return (
        latest.recognised
        and is_accepted(item, latest.document_type)
        and latest.status != DocumentStatus.REJECTED
    )


def missing_items(items: Iterable[str], latest_by_item: Mapping[str, DocumentSnapshot]) -> list[str]:
    return [item for item in items if not item_satisfied(item, latest_by_item.get(item))]


def assert_complete(items: Iterable[str], latest_by_item: Mapping[str, DocumentSnapshot]) -> None:
    missing = missing_items(items, latest_by_item)
    if missing:
        raise ChecklistIncompleteError(missing)
