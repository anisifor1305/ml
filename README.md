# ML learning track

Учебный репозиторий для практики по ML / AI Research Track.

Инженерная сессия E02: [запуск сервиса, модель, SQL и EDA](docs/E02_README.md).

## Запуск

```bash
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

## Структура

Текущая инженерная сессия: [E03 — линейная алгебра и поиск в Docker](docs/e03/README.md).
Начало: [этап 1 — векторы](docs/e03/01_VECTORS.md).

- `docs/` — учебный план, календарь, правила трека и шпаргалки;
- `exercises/block_00_tools/` — вводный блок, занятия 02–14 и контрольная;
- `exercises/block_01_math/` — математика, начиная с занятия 15;
- `exercises/engineering/` — инженерные сессии (сейчас E02);
- `exercises/data/`, `exercises/sql/`, `exercises/outputs/` — данные, SQL-запросы и результаты;
- `scripts/` — исполняемый код;
- `tests/` — автоматические тесты;
- `src/` — переиспользуемый код;
- `notebooks/` — исследовательские ноутбуки;
- `configs/` — конфигурации будущих экспериментов;
- `data/` — локальные данные; реальные данные не попадают в Git.


