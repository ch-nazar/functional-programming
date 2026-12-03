from __future__ import annotations

from copy import deepcopy

from core import (
    AthleteResult,
    aggregate_attempts,
    compose,
    is_active_participant,
    make_results_processor,
    with_scores,
)

SAMPLE_DATA: list[AthleteResult] = [
    {
        "id": 1,
        "athlete": "Alex",
        "category": "pro",
        "status": "active",
        "attempts": [9.0, 9.5, 9.2],
    },
    {
        "id": 2,
        "athlete": "Ira",
        "category": "junior",
        "status": "active",
        "attempts": [8.0, 8.5, 8.8],
    },
    {
        "id": 3,
        "athlete": "Max",
        "category": "pro",
        "status": "disqualified",
        "attempts": [10.0, 9.9],
    },
]


def test_referential_transparency() -> None:
    processor = make_results_processor(
        aggregate_fn=max,
        bonus_fn=lambda s, cat: s + 0.5 if cat == "pro" else s,
        qualify_fn=lambda s, _cat: s >= 9.0,
    )
    r1 = processor(SAMPLE_DATA)
    r2 = processor(SAMPLE_DATA)
    assert r1 == r2


def test_no_mutation() -> None:
    original = deepcopy(SAMPLE_DATA)
    processor = make_results_processor(
        aggregate_fn=lambda xs: sum(xs) / len(xs),
        bonus_fn=lambda s, _cat: s * 1.1,
        qualify_fn=lambda s, _cat: s >= 8.0,
    )
    result = processor(SAMPLE_DATA)
    assert SAMPLE_DATA == original
    assert result["count"] == 2


def test_callable_policies_and_qualification() -> None:
    processor = make_results_processor(
        aggregate_fn=max,
        bonus_fn=lambda s, cat: s + 1.0 if cat == "pro" else s - 0.5,
        qualify_fn=lambda s, cat: s >= (10.0 if cat == "pro" else 8.5),
    )
    report = processor(SAMPLE_DATA)
    results = report["results"]
    assert isinstance(results, list)
    assert len(results) == 2
    assert results[0]["final_score"] == 10.5
    assert results[0]["qualified"] is True
    assert results[1]["final_score"] == 8.3
    assert results[1]["qualified"] is False
    assert report["qualified_count"] == 1


def test_pure_helpers_and_compose() -> None:
    rec: AthleteResult = {
        "id": 10,
        "athlete": "Test",
        "category": "pro",
        "status": "active",
        "attempts": [5.0, 7.0],
    }
    assert is_active_participant(rec) is True
    assert aggregate_attempts(rec, max) == 7.0
    updated = with_scores(rec, base_score=7.0, final_score=8.0, qualified=True)
    assert "final_score" not in rec
    assert updated["final_score"] == 8.0

    def add_three(x: int) -> int:
        return x + 3

    def double(x: int) -> int:
        return x * 2

    f = compose(double, add_three)
    assert f(4) == 14
