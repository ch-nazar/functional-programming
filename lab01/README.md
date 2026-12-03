# Лабораторна робота №1 (Варіант 15: Спортивні результати)

## Мета
Реалізувати обробку спортивних результатів у функціональному стилі:
- чисті функції без мутацій вхідних структур і без глобального стану;
- ізоляція побічних ефектів (I/O винесено в `main.py`);
- параметризація політик агрегації, бонусу/штрафу та кваліфікації через `typing.Callable`.

## Структура
- `core.py` — чисте ядро (`AthleteResult`, `is_active_participant`, `aggregate_attempts`, `with_scores`, `make_results_processor`, `compose`).
- `main.py` — оболонка з вхідними даними та виводом звіту (`render_report`, `run`).
- `tests/test_core.py` — тести `pytest` на референтну прозорість, відсутність мутацій та `Callable`-політики.
- `requirements.txt` — залежності (`pytest`, `mypy`, `black`, `ruff`).

## Запуск
```bash
python main.py
pytest -q
mypy --strict .
black --check core.py main.py tests/test_core.py
ruff check core.py main.py tests/test_core.py
```
