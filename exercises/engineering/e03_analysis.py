"""Готовые рисунок и замер E03. Запускай после этапов 1–2.

Полный замер: .venv/bin/python exercises/engineering/e03_analysis.py
Ручное умножение 500 × 500 может занять заметное время; не прерывай без причины.
"""

import json
import platform
import sys
from pathlib import Path
from time import perf_counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from mldata.linalg import manual, numpy_impl  # noqa: E402

OUTPUT = Path(__file__).resolve().parents[1] / "outputs" / "e03"


def make_plot(path):
    angles = np.linspace(0, 2 * np.pi, 361)
    fig, ax = plt.subplots(figsize=(6, 6))
    try:
        ax.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], label="L1")
        ax.plot(np.cos(angles), np.sin(angles), label="L2")
        ax.plot([1, 1, -1, -1, 1], [1, -1, -1, 1, 1], label="L∞")
        ax.set(xlabel="x₁", ylabel="x₂", title="Границы единичных шаров: норма = 1")
        ax.set_aspect("equal")
        ax.legend()
        ax.grid(alpha=0.2)
        fig.tight_layout()
        fig.savefig(path, dpi=140, bbox_inches="tight")
    finally:
        plt.close(fig)


def main():
    # Проверяем готовность до большого замера.
    manual.matmul([[1.0]], [[1.0]])
    numpy_impl.matmul([[1.0]], [[1.0]])
    small_vector_rejected = False
    try:
        manual.cosine_similarity([1e-14, 0.0], [1.0, 0.0])
    except ValueError:
        small_vector_rejected = True
    assert small_vector_rejected, "Сначала обработай малые нормы в cosine_similarity"
    tiny = np.array([1e-200, 0.0])
    with np.errstate(divide="ignore", invalid="ignore", under="ignore"):
        raw = np.dot(tiny, tiny) / (np.linalg.norm(tiny) * np.linalg.norm(tiny))
    print("Без проверки нормы для [1e-200, 0] обычная формула дала:", raw, flush=True)
    rng = np.random.default_rng(42)
    size = 500
    a, b = rng.normal(size=(size, size)), rng.normal(size=(size, size))
    a_list, b_list = a.tolist(), b.tolist()
    print("Ручной matmul 500 × 500: начало замера...", flush=True)
    start = perf_counter()
    result_manual = manual.matmul(a_list, b_list)
    manual_seconds = perf_counter() - start
    print(f"Готово за {manual_seconds:.3f} с. Замеряю NumPy...", flush=True)
    numpy_impl.matmul(a, b)  # Прогрев до замера.
    times = []
    for _ in range(3):
        start = perf_counter()
        result_numpy = numpy_impl.matmul(a, b)
        times.append(perf_counter() - start)
    numpy_seconds = min(times)
    error = float(np.max(np.abs(np.asarray(result_manual) - result_numpy)))
    assert error <= 1e-10, f"Результаты расходятся: {error}"
    report = {
        "seed": 42,
        "size": size,
        "python": sys.version.split()[0],
        "numpy": np.__version__,
        "platform": platform.platform(),
        "manual_seconds": manual_seconds,
        "numpy_seconds": numpy_seconds,
        "speedup": manual_seconds / numpy_seconds,
        "max_abs_error": error,
        "small_vector_rejected": small_vector_rejected,
        "unsafe_tiny_cosine": float(raw) if np.isfinite(raw) else None,
    }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    make_plot(OUTPUT / "unit_balls.png")
    (OUTPUT / "analysis.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    )
    print(f"Ускорение: {report['speedup']:.1f}; ошибка: {error:.3g}")
    print(f"Артефакты: {OUTPUT}. Теперь заполни docs/e03/ANALYSIS.md.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as error:
        raise SystemExit(f"Сначала закончи этапы 1–2: {error}")
