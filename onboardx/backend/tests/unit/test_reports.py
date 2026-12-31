"""Integer report aggregation over timeline data (AC-10)."""

import pytest

from onboardx.domain.reports import CaseFact, DecisionFact, TransitionFact, summarise

H = 3600


def flow(case_id, start, *steps):
    """steps: (state, seconds after start) in order, starting from INITIATED at 0."""
    out = [TransitionFact(case_id, None, "INITIATED", start)]
    prev = "INITIATED"
    for state, offset in steps:
        out.append(TransitionFact(case_id, prev, state, start + offset))
        prev = state
    return out


def approved_and_review():
    cases = [
        CaseFact("OBX-000001", "SAVINGS", "APPROVED", 0),
        CaseFact("OBX-000002", "SAVINGS", "MANUAL_REVIEW", 100),
    ]
    transitions = flow(
        "OBX-000001", 0, ("DOCS_SUBMITTED", 600), ("SCREENED", 601), ("CLASSIFIED", 602), ("APPROVED", 1800)
    ) + flow("OBX-000002", 100, ("DOCS_SUBMITTED", 300), ("SCREENED", 301), ("CLASSIFIED", 302), ("MANUAL_REVIEW", 302))
    decisions = [DecisionFact("OBX-000001", "APPROVED", ()), DecisionFact("OBX-000002", "MANUAL_REVIEW", ("PEP_MATCH",))]
    return cases, transitions, decisions


@pytest.mark.ac("AC-10")
def test_ac10_1_funnel_and_backlog():
    cases, transitions, decisions = approved_and_review()
    report = summarise(cases, transitions, decisions, [], now=1000)
    assert report["funnel"]["INITIATED"] == 2
    assert report["funnel"]["APPROVED"] == 1
    assert report["funnel"]["MANUAL_REVIEW"] == 1
    assert report["funnel"]["REJECTED"] == 0
    assert report["manual_review_backlog"] == {"count": 1, "oldest_age_seconds": 1000 - 402}


def test_tat_by_product_uses_integer_division():
    cases = [CaseFact("A", "SAVINGS", "APPROVED", 0), CaseFact("B", "SAVINGS", "REJECTED", 0)]
    transitions = flow("A", 0, ("DOCS_SUBMITTED", 1), ("SCREENED", 2), ("CLASSIFIED", 3), ("APPROVED", 10)) + flow(
        "B", 0, ("DOCS_SUBMITTED", 1), ("SCREENED", 2), ("CLASSIFIED", 3), ("REJECTED", 5)
    )
    report = summarise(cases, transitions, [], [], now=100)
    assert report["tat_by_product"]["SAVINGS"] == {"decided_cases": 2, "avg_seconds": 7}
    assert report["tat_by_product"]["NRE"] == {"decided_cases": 0, "avg_seconds": None}
    assert isinstance(report["tat_by_product"]["SAVINGS"]["avg_seconds"], int)


def test_avg_time_per_stage():
    cases, transitions, decisions = approved_and_review()
    report = summarise(cases, transitions, decisions, [], now=1000)
    stages = {(s["from"], s["to"]): s for s in report["avg_time_per_stage"]}
    assert stages[("INITIATED", "DOCS_SUBMITTED")] == {
        "from": "INITIATED", "to": "DOCS_SUBMITTED", "count": 2, "avg_seconds": 450,
    }
    assert stages[("CLASSIFIED", "APPROVED")]["avg_seconds"] == 1198
    assert report["avg_time_per_stage"][0]["from"] == "INITIATED"


@pytest.mark.ac("AC-10")
def test_ac10_2_top_rejection_reasons_counts_decisions_and_documents():
    decisions = [
        DecisionFact("A", "REJECTED", ("POLICY_DECLINE",)),
        DecisionFact("B", "REJECTED", ("AGE_BELOW_MINIMUM",)),
        DecisionFact("C", "MANUAL_REVIEW", ("PEP_MATCH",)),
    ]
    doc_reasons = ["DOC_ILLEGIBLE", "DOC_ILLEGIBLE", "DOC_EXPIRED", "DOC_MISMATCH", "DOC_INCOMPLETE"]
    report = summarise([], [], decisions, doc_reasons, now=0)
    top = report["top_rejection_reasons"]
    assert top[0] == {"reason_code": "DOC_ILLEGIBLE", "count": 2}
    assert len(top) == 5
    # Ties at count 1 are ordered by code, so the five-entry cap drops the last codes.
    assert [r["reason_code"] for r in top] == [
        "DOC_ILLEGIBLE", "AGE_BELOW_MINIMUM", "DOC_EXPIRED", "DOC_INCOMPLETE", "DOC_MISMATCH",
    ]
    assert all(r["reason_code"] != "PEP_MATCH" for r in top)
    small = summarise([], [], decisions[:1], [], now=0)
    assert small["top_rejection_reasons"] == [{"reason_code": "POLICY_DECLINE", "count": 1}]


@pytest.mark.ac("AC-10")
def test_ac10_4_dropped_leads_after_72_hours():
    cases = [
        CaseFact("OLD", "SAVINGS", "INITIATED", 0),
        CaseFact("EDGE", "SAVINGS", "INITIATED", 1 * H),
        CaseFact("DONE", "SAVINGS", "APPROVED", 0),
    ]
    report = summarise(cases, [], [], [], now=73 * H)
    assert report["dropped_leads"] == 1


def test_empty_backlog():
    report = summarise([], [], [], [], now=0)
    assert report["manual_review_backlog"] == {"count": 0, "oldest_age_seconds": None}
    assert report["avg_time_per_stage"] == []
