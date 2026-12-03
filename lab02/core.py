from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from functools import reduce
from itertools import islice
from typing import Any, TypedDict


class StudentRecord(TypedDict, total=False):
    id: int
    name: str
    group: str
    lab_scores: list[float]
    total_score: float
    avg_lab: float


class Stats(TypedDict):
    count: float
    total_score: float
    avg_score: float


def compose(*funcs: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """Compose functions right-to-left: compose(f, g)(x) == f(g(x))."""
    return lambda x: reduce(lambda acc, fn: fn(acc), reversed(funcs), x)


# --- Чисті трансформації ---


def normalize_names() -> Callable[[Iterable[StudentRecord]], Iterator[StudentRecord]]:
    """Normalize student names to Title Case without mutating input records."""
    return lambda recs: (
        {**r, "name": str(r.get("name", "")).strip().title()} for r in recs
    )


def with_lab_scores() -> Callable[[Iterable[StudentRecord]], Iterator[StudentRecord]]:
    """Compute total_score and avg_lab from lab_scores."""

    def _calc(r: StudentRecord) -> StudentRecord:
        scores = r.get("lab_scores", []) or []
        total = float(sum(scores))
        avg = total / len(scores) if scores else 0.0
        return {**r, "total_score": total, "avg_lab": avg}

    return lambda recs: map(_calc, recs)


def boost_group(
    group: str, bonus: float
) -> Callable[[Iterable[StudentRecord]], Iterator[StudentRecord]]:
    """Add bonus points to total_score for students in the target group."""
    return lambda recs: (
        {
            **r,
            "total_score": float(r.get("total_score", 0.0))
            + (bonus if r.get("group") == group else 0.0),
        }
        for r in recs
    )


def only_admitted(
    min_score: float = 60.0,
) -> Callable[[Iterable[StudentRecord]], Iterator[StudentRecord]]:
    """Filter students who reached at least min_score."""
    return lambda recs: filter(
        lambda r: float(r.get("total_score", 0.0)) >= min_score,
        recs,
    )


def sort_by_score_desc() -> Callable[[Iterable[StudentRecord]], list[StudentRecord]]:
    """Sort students by total_score descending, then by id ascending."""
    return lambda recs: sorted(
        recs,
        key=lambda r: (-float(r.get("total_score", 0.0)), int(r.get("id", 0))),
    )


def take(n: int) -> Callable[[Iterable[StudentRecord]], list[StudentRecord]]:
    """Take Top-N records."""
    return lambda recs: list(islice(recs, max(0, n)))


# --- reduce-агрегація ---


def reduce_stats(recs: Iterable[StudentRecord]) -> Stats:
    """Aggregate count, total_score, and avg_score using functools.reduce."""
    init = {"count": 0.0, "total_score": 0.0}
    acc = reduce(
        lambda a, r: {
            "count": a["count"] + 1.0,
            "total_score": a["total_score"] + float(r.get("total_score", 0.0)),
        },
        recs,
        init,
    )
    count = acc["count"]
    avg_score = acc["total_score"] / count if count else 0.0
    return {
        "count": count,
        "total_score": acc["total_score"],
        "avg_score": avg_score,
    }


# --- Складання конвеєра ---


def build_pipeline(
    top_n: int = 3,
    group: str = "CS-21",
    bonus: float = 5.0,
    min_score: float = 60.0,
) -> Callable[[Iterable[StudentRecord]], list[StudentRecord]]:
    """Build the full transformation pipeline using functional composition."""
    return compose(
        take(top_n),
        sort_by_score_desc(),
        only_admitted(min_score),
        boost_group(group, bonus),
        with_lab_scores(),
        normalize_names(),
    )
