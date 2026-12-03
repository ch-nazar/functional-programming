from __future__ import annotations

from copy import deepcopy
from typing import List

from core import (
    StudentRecord,
    boost_group,
    build_pipeline,
    compose,
    normalize_names,
    only_admitted,
    reduce_stats,
    sort_by_score_desc,
    take,
    with_lab_scores,
)

SAMPLE_DATA: List[StudentRecord] = [
    {"id": 1, "name": " alex ", "group": "CS-21", "lab_scores": [20.0, 20.0, 20.0]},
    {"id": 2, "name": "ira", "group": "CS-22", "lab_scores": [30.0, 25.0, 20.0]},
    {"id": 3, "name": "max", "group": "CS-21", "lab_scores": [10.0, 15.0, 20.0]},
    {"id": 4, "name": "olga", "group": "CS-22", "lab_scores": [25.0, 25.0, 25.0]},
]


def test_no_mutation() -> None:
    original = deepcopy(SAMPLE_DATA)
    pipeline = build_pipeline(top_n=3, group="CS-21", bonus=5.0, min_score=60.0)
    _ = pipeline(SAMPLE_DATA)
    assert SAMPLE_DATA == original


def test_pipeline_top_n_and_tie_breaker() -> None:
    pipeline = build_pipeline(top_n=3, group="CS-21", bonus=5.0, min_score=60.0)
    result = pipeline(SAMPLE_DATA)
    # id=2: 75.0, id=4: 75.0 (tie-breaker: id=2 before id=4), id=1: 60 + 5 = 65.0
    # id=3: 45 + 5 = 50.0 (filtered out by min_score=60.0)
    assert [r["id"] for r in result] == [2, 4, 1]
    assert [r["name"] for r in result] == ["Ira", "Olga", "Alex"]
    assert result[2]["total_score"] == 65.0


def test_reduce_stats() -> None:
    pipeline = build_pipeline(top_n=2, group="CS-21", bonus=5.0, min_score=60.0)
    top2 = pipeline(SAMPLE_DATA)
    stats = reduce_stats(top2)
    assert stats["count"] == 2.0
    assert stats["total_score"] == 150.0
    assert stats["avg_score"] == 75.0

    empty_stats = reduce_stats([])
    assert empty_stats == {"count": 0.0, "total_score": 0.0, "avg_score": 0.0}


def test_compose_and_individual_steps() -> None:
    step = compose(
        take(2),
        sort_by_score_desc(),
        only_admitted(50.0),
        boost_group("CS-21", 10.0),
        with_lab_scores(),
        normalize_names(),
    )
    res = step(SAMPLE_DATA)
    assert len(res) == 2
    assert res[0]["id"] == 2
