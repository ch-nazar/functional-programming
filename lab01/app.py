from __future__ import annotations

from core import AthleteResult, ProcessingReport, make_results_processor


def sample_results() -> list[AthleteResult]:
    """Return fresh sample input so no shared mutable module state exists."""
    return [
        {
            "id": 1,
            "athlete": "Олександр Коваленко",
            "category": "pro",
            "status": "active",
            "attempts": [9.4, 9.8, 9.6],
        },
        {
            "id": 2,
            "athlete": "Ірина Мельник",
            "category": "junior",
            "status": "active",
            "attempts": [8.5, 8.9, 9.1],
        },
        {
            "id": 3,
            "athlete": "Дмитро Шевченко",
            "category": "pro",
            "status": "disqualified",
            "attempts": [9.9, 9.7, 9.8],
        },
        {
            "id": 4,
            "athlete": "Марія Ткаченко",
            "category": "amateur",
            "status": "active",
            "attempts": [7.2, 7.5, 7.8],
        },
    ]


def render_report(report: ProcessingReport) -> None:
    """I/O shell: print formatted results to stdout."""
    for item in report["results"]:
        print(
            f"#{item['id']} {item['athlete']} ({item['category']}): "
            f"base={item['base_score']:.2f}, final={item['final_score']:.2f}, "
            f"qualified={item['qualified']}"
        )
    print(
        f"Summary -> count={report['count']}, "
        f"qualified={report['qualified_count']}, "
        f"avg_score={report['avg_score']:.2f}"
    )


def run() -> None:
    processor = make_results_processor(
        aggregate_fn=max,
        bonus_fn=lambda score, cat: score + 0.5 if cat == "pro" else score,
        qualify_fn=lambda score, cat: score >= (9.5 if cat == "pro" else 8.5),
    )
    report = processor(sample_results())
    render_report(report)


if __name__ == "__main__":
    run()
