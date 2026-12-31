"""AML and PEP watchlist matching (AC-05)."""

import pytest

from onboardx.domain.screening import (
    RULE_EXACT,
    RULE_TOKENSET,
    WatchlistEntry,
    normalise_name,
    reason_codes,
    screen,
)

WATCHLIST = [
    WatchlistEntry("WL-0001", "Viktor Andrel Kasimov", "SANCTIONS"),
    WatchlistEntry("WL-0002", "Maria Lucia Fenwright", "PEP"),
    WatchlistEntry("WL-0003", "Rajan Pratap Sethuraman", "PEP"),
    WatchlistEntry("WL-0004", "Orlo Benedikt Strand", "SANCTIONS"),
    WatchlistEntry("WL-0005", "Amara Okonjo Bell", "PEP"),
]


def test_normalise_name_lowercases_strips_punctuation_and_collapses_spaces():
    assert normalise_name("  Dr.  Maria   LUCIA, Fenwright ") == "dr maria lucia fenwright"
    assert normalise_name("O'Neil-Smith") == "oneilsmith"


@pytest.mark.ac("AC-05")
def test_ac05_exact_match_is_a_sanctions_hit():
    hits = screen("Viktor Andrel Kasimov", WATCHLIST)
    assert [(h.entry_id, h.list_type, h.rule) for h in hits] == [("WL-0001", "SANCTIONS", RULE_EXACT)]
    assert reason_codes(hits) == ["AML_WATCHLIST_HIT"]


@pytest.mark.ac("AC-05")
def test_ac05_exact_match_ignores_case_and_punctuation():
    hits = screen("viktor  andrel KASIMOV.", WATCHLIST)
    assert hits[0].rule == RULE_EXACT


@pytest.mark.ac("AC-05")
def test_ac05_token_set_match_with_extra_title_is_a_pep_hit():
    hits = screen("Dr. Maria Lucia Fenwright", WATCHLIST)
    assert [(h.entry_id, h.list_type, h.rule) for h in hits] == [("WL-0002", "PEP", RULE_TOKENSET)]
    assert reason_codes(hits) == ["PEP_MATCH"]


@pytest.mark.ac("AC-05")
def test_ac05_missing_token_is_not_a_hit():
    assert screen("Maria Fenwright", WATCHLIST) == []
    assert reason_codes([]) == []


def test_token_order_does_not_matter_for_token_set():
    hits = screen("Fenwright Maria Lucia", WATCHLIST)
    assert hits[0].rule == RULE_TOKENSET


def test_partial_token_is_not_a_match():
    assert screen("Viktor Andrel Kasimova", WATCHLIST) == []


def test_multiple_hits_give_both_reason_codes_once_each():
    entries = WATCHLIST + [WatchlistEntry("WL-0009", "Amara Bell", "SANCTIONS")]
    hits = screen("Amara Okonjo Bell", entries)
    assert {h.entry_id for h in hits} == {"WL-0005", "WL-0009"}
    assert reason_codes(hits) == ["AML_WATCHLIST_HIT", "PEP_MATCH"]
