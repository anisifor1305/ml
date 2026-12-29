"""Проверки E03: каждый алгоритм проверяется и показывается отдельно.

Пример: .venv/bin/python exercises/engineering/e03_check.py 1
Число выбирает этап; без числа проверяются все шесть.
Внутри этапа видны каждая функция, число успешных случаев и конкретные ошибки.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from exercises.engineering.e03 import acceptance as checks  # noqa: E402


def print_function_report(report):
    count = f"{report.passed}/{report.total} случаев"
    if report.ok:
        print(f"  OK          {report.name}: {count}")
    elif report.failures:
        print(f"  ОШИБКА      {report.name}: {count}")
    else:
        print(f"  НЕ ГОТОВО   {report.name}: {count}")
    for title, message in report.failures:
        print(f"    • {title}")
        for line in message.strip().splitlines():
            print(f"      {line}")
    if report.pending:
        title, message = report.pending[0]
        print(f"    Не выполнено случаев: {len(report.pending)}. {message or title}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", nargs="?", type=int, choices=range(1, 7))
    args = parser.parse_args()
    titles = [
        "Векторы",
        "Матрицы и ранг",
        "Числа, рисунок и скорость",
        "Поиск и API",
        "Docker-запуск",
        "Размер образа и воспроизводимость",
    ]
    passed = 0
    selected = [args.stage] if args.stage else list(range(1, 7))
    for number in selected:
        print(f"\nЭтап {number}/6 — {titles[number - 1]}")
        reports = []
        for name, cases in checks.checks_for_stage(number):
            report = checks.run_cases(name, cases)
            reports.append(report)
            print_function_report(report)
        ready = sum(report.ok for report in reports)
        print(f"  Готово проверок функций/результатов: {ready}/{len(reports)}.")
        if ready == len(reports):
            passed += 1
            print(f"Этап {number}/6 — OK")
        else:
            print(f"Этап {number}/6 — пока не завершён")
    print(f"\nПройдено выбранных этапов: {passed}/{len(selected)}.")
    if passed != len(selected):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
