"""Report aggregation over timeline facts (reports_spec.md). Whole seconds, integer division."""

from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any

from onboardx.domain.lifecycle import TERMINAL_STATES, State
from onboardx.domain.validation import PRODUCTS

DROPPED_AFTER_SECONDS = 72 * 3600
TOP_REASONS = 5


@dataclass(frozen=True)
class CaseFact:
    case_id: str
    product: str
    state: str
    created_at: int


@dataclass(frozen=True)
class TransitionFact:
    case_id: str
    from_state: str | None  # None for the creation event into INITIATED
    to_state: str
    at: int


@dataclass(frozen=True)
class DecisionFact:
    case_id: str
    outcome: str
    reason_codes: tuple[str, ...]


def _avg(values: list[int]) -> int | None:
    return sum(values) // len(values) if values else None


def _by_case(transitions: Iterable[TransitionFact]) -> dict[str, list[TransitionFact]]:
    grouped: dict[str, list[TransitionFact]] = defaultdict(list)
    for t in transitions:
        grouped[t.case_id].append(t)
    return grouped


def _funnel(transitions: list[TransitionFact]) -> dict[str, int]:
    reached: dict[str, set[str]] = {s.value: set() for s in State}
    for t in transitions:
        reached[t.to_state].add(t.case_id)
    return {state: len(ids) for state, ids in reached.items()}


def _tat(cases: list[CaseFact], grouped: dict[str, list[TransitionFact]]) -> dict[str, dict[str, Any]]:
    durations: dict[str, list[int]] = {p: [] for p in PRODUCTS}
    for case in cases:
        history = grouped.get(case.case_id, [])
        start = next((t.at for t in history if t.to_state == State.INITIATED), case.created_at)
        end = next((t.at for t in history if t.to_state in TERMINAL_STATES), None)
        if end is not None:
            durations.setdefault(case.product, []).append(end - start)
    return {p: {"decided_cases": len(v), "avg_seconds": _avg(v)} for p, v in durations.items()}


def _stages(grouped: dict[str, list[TransitionFact]]) -> list[dict[str, Any]]:
    samples: dict[tuple[str, str], list[int]] = defaultdict(list)
    for history in grouped.values():
        entered: dict[str, int] = {}
        for t in history:
            if t.from_state is not None and t.from_state in entered:
                samples[(t.from_state, t.to_state)].append(t.at - entered[t.from_state])
            entered[t.to_state] = t.at
    order = {s.value: i for i, s in enumerate(State)}
    keys = sorted(samples, key=lambda k: (order[k[0]], order[k[1]]))
    return [{"from": f, "to": to, "count": len(samples[(f, to)]), "avg_seconds": _avg(samples[(f, to)])} for f, to in keys]


def _backlog(cases: list[CaseFact], grouped: dict[str, list[TransitionFact]], now: int) -> dict[str, Any]:
    ages = []
    for case in cases:
        if case.state == State.MANUAL_REVIEW:
            entries = [t.at for t in grouped.get(case.case_id, []) if t.to_state == State.MANUAL_REVIEW]
            ages.append(now - (max(entries) if entries else case.created_at))
    return {"count": len(ages), "oldest_age_seconds": max(ages) if ages else None}


def _top_reasons(decisions: Iterable[DecisionFact], document_reasons: Iterable[str]) -> list[dict[str, Any]]:
    counts: Counter[str] = Counter(document_reasons)
    for d in decisions:
        if d.outcome == State.REJECTED:
            counts.update(d.reason_codes)
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:TOP_REASONS]
    return [{"reason_code": code, "count": n} for code, n in ranked]


def summarise(
    cases: Iterable[CaseFact],
    transitions: Iterable[TransitionFact],
    decisions: Iterable[DecisionFact],
    document_rejection_reasons: Iterable[str],
    now: int,
) -> dict[str, Any]:
    case_list = list(cases)
    transition_list = list(transitions)
    grouped = _by_case(transition_list)
    return {
        "tat_by_product": _tat(case_list, grouped),
        "funnel": _funnel(transition_list),
        "manual_review_backlog": _backlog(case_list, grouped, now),
        "avg_time_per_stage": _stages(grouped),
        "top_rejection_reasons": _top_reasons(decisions, document_rejection_reasons),
        "dropped_leads": sum(
            1 for c in case_list if c.state == State.INITIATED and now - c.created_at > DROPPED_AFTER_SECONDS
        ),
    }
