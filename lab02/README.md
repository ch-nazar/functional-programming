# Лабораторна робота №2 (Варіант 15: Результати лабораторних робіт)

## Мета
Побудувати функціональний конвеєр перетворень над списком записів студентів без мутації вхідних даних із використанням функцій вищого порядку, `lambda`, `map`/`filter`/`reduce` та функціональної композиції (`compose`).

## Структура
- `core.py` — чисті трансформації (`StudentRecord`, `normalize_names`, `with_lab_scores`, `boost_group`, `only_admitted`, `sort_by_score_desc`, `take`), `reduce_stats`, `compose`, `build_pipeline`.
- `app.py` — CLI-оболонка (I/O).
- `tests/test_core.py` — `pytest`-тести (відсутність мутацій, Top-N, тай-брейкер, `reduce_stats`, `compose`).
- `pyproject.toml`, `requirements.txt` — конфігурація `black`, `ruff`, `mypy` та залежності.

## Запуск
```bash
python app.py --top 3 --group CS-21 --bonus 5.0 --min-score 60.0
pytest -q
mypy core.py app.py tests/test_core.py
black --check core.py app.py tests/test_core.py
ruff check core.py app.py tests/test_core.py
```
