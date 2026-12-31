"""AML and PEP watchlist matching (screening_spec.md)."""

from collections.abc import Iterable
from dataclasses import dataclass

RULE_EXACT = "SCR-EXACT-v1"
RULE_TOKENSET = "SCR-TOKENSET-v1"
REASON_BY_LIST = {"SANCTIONS": "AML_WATCHLIST_HIT", "PEP": "PEP_MATCH"}
LIST_TYPES = tuple(REASON_BY_LIST)


@dataclass(frozen=True)
class WatchlistEntry:
    entry_id: str
    full_name: str
    list_type: str


@dataclass(frozen=True)
class Hit:
    entry_id: str
    list_type: str
    rule: str


def normalise_name(name: str) -> str:
    """Lower case, punctuation removed, runs of whitespace collapsed to one space."""
    kept = "".join(ch for ch in name.lower() if ch.isalnum() or ch.isspace())
    return " ".join(kept.split())


def _match_rule(prospect: str, entry: str) -> str | None:
    if not entry:
        return None
    if prospect == entry:
        return RULE_EXACT
    if set(entry.split()) <= set(prospect.split()):
        return RULE_TOKENSET
    return None


def screen(prospect_name: str, entries: Iterable[WatchlistEntry]) -> list[Hit]:
    prospect = normalise_name(prospect_name)
    hits: list[Hit] = []
    for entry in entries:
        rule = _match_rule(prospect, normalise_name(entry.full_name))
        if rule is not None:
            hits.append(Hit(entry.entry_id, entry.list_type, rule))
    return hits


def reason_codes(hits: Iterable[Hit]) -> list[str]:
    """Reason codes for the hits, in a fixed order, each at most once."""
    present = {hit.list_type for hit in hits}
    return [REASON_BY_LIST[lt] for lt in LIST_TYPES if lt in present]
