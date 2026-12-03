from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import TypedDict, TypeVar

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")


class AthleteResult(TypedDict, total=False):
    id: int
    athlete: str
    category: str
    status: str
    attempts: list[float]
    base_score: float
    final_score: float
    qualified: bool


class ProcessingReport(TypedDict):
    count: int
    qualified_count: int
    total_score: float
    avg_score: float
    results: list[AthleteResult]


AggregateFn = Callable[[list[float]], float]
BonusFn = Callable[[float, str], float]
QualifyFn = Callable[[float, str], bool]


def compose(f: Callable[[B], C], g: Callable[[A], B]) -> Callable[[A], C]:
    """Compose two unary functions: (f o g)(x) = f(g(x))."""
    return lambda x: f(g(x))


def is_active_participant(record: AthleteResult) -> bool:
    """Return True if the athlete's status allows participation."""
    return record.get("status", "").strip().lower() == "active"


def aggregate_attempts(
    record: AthleteResult,
    aggregator: AggregateFn,
) -> float:
    """Compute base score from attempts using the provided aggregation policy."""
    attempts = record.get("attempts", [])
    if not attempts:
        return 0.0
    return float(aggregator(attempts))


def with_scores(
    record: AthleteResult,
    *,
    base_score: float,
    final_score: float,
    qualified: bool,
) -> AthleteResult:
    """Return a new AthleteResult dict with computed fields without mutating input."""
    return {
        **record,
        "base_score": base_score,
        "final_score": final_score,
        "qualified": qualified,
    }


def make_results_processor(
    *,
    aggregate_fn: AggregateFn,
    bonus_fn: BonusFn,
    qualify_fn: QualifyFn,
) -> Callable[[Iterable[AthleteResult]], ProcessingReport]:
    """Factory that builds a pure processor parameterized by Callable policies."""

    def process(records: Iterable[AthleteResult]) -> ProcessingReport:
        processed: list[AthleteResult] = []
        qualified_count = 0
        total_final_score = 0.0

        for record in records:
            if not is_active_participant(record):
                continue

            category = str(record.get("category", ""))
            base_score = aggregate_attempts(record, aggregate_fn)
            final_score = float(bonus_fn(base_score, category))
            qualified = bool(qualify_fn(final_score, category))

            new_record = with_scores(
                record,
                base_score=base_score,
                final_score=final_score,
                qualified=qualified,
            )
            processed.append(new_record)
            total_final_score += final_score
            if qualified:
                qualified_count += 1

        count = len(processed)
        avg_score = total_final_score / count if count else 0.0
        return {
            "count": count,
            "qualified_count": qualified_count,
            "total_score": total_final_score,
            "avg_score": avg_score,
            "results": processed,
        }

    return process
