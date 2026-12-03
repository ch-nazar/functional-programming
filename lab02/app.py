from __future__ import annotations

import argparse
from typing import List

from core import StudentRecord, build_pipeline, reduce_stats

SAMPLE_STUDENTS: List[StudentRecord] = [
    {
        "id": 1,
        "name": "  олександр коваленко ",
        "group": "CS-21",
        "lab_scores": [18.0, 20.0, 22.0, 20.0],
    },
    {
        "id": 2,
        "name": "ірина мельник",
        "group": "CS-22",
        "lab_scores": [25.0, 24.0, 23.0, 22.0],
    },
    {
        "id": 3,
        "name": "дмитро шевченко",
        "group": "CS-21",
        "lab_scores": [12.0, 15.0, 10.0, 14.0],
    },
    {
        "id": 4,
        "name": "марія ткаченко",
        "group": "CS-21",
        "lab_scores": [20.0, 22.0, 21.0, 22.0],
    },
    {
        "id": 5,
        "name": "андрій бондар",
        "group": "CS-22",
        "lab_scores": [19.0, 20.0, 21.0, 20.0],
    },
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Lab 2 (Variant 15): Lab scores functional pipeline"
    )
    parser.add_argument("--top", type=int, default=3, help="Top-N students")
    parser.add_argument("--group", type=str, default="CS-21", help="Bonus group")
    parser.add_argument("--bonus", type=float, default=5.0, help="Group bonus")
    parser.add_argument("--min-score", type=float, default=60.0, help="Admission min")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    pipeline = build_pipeline(
        top_n=args.top,
        group=args.group,
        bonus=args.bonus,
        min_score=args.min_score,
    )
    top_students = pipeline(SAMPLE_STUDENTS)
    stats = reduce_stats(top_students)

    for s in top_students:
        print(
            f"#{s['id']} {s['name']} [{s['group']}]: "
            f"total={s['total_score']:.1f}, avg_lab={s['avg_lab']:.2f}"
        )
    print(
        f"Stats -> count={int(stats['count'])}, "
        f"total_score={stats['total_score']:.1f}, "
        f"avg_score={stats['avg_score']:.2f}"
    )


if __name__ == "__main__":
    main()
