"""Занятие 19: линейные преобразования, три коротких задания.

Условия: docs/ПРАКТИКА_19_ПРЕОБРАЗОВАНИЯ.md
Запуск: .venv/bin/python exercises/block_01_math/lesson_19.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUTPUT = Path(__file__).resolve().parents[1] / "outputs" / "lesson_19"


def task_1_matrices() -> tuple:
    """Верни четыре NumPy-матрицы формы (2, 2) в указанном порядке:

    1. Удвоить горизонтальную координату, вертикальную сохранить.
    2. Повернуть на 90 градусов против часовой стрелки.
    3. Отразить относительно вертикальной оси (сменить знак первой координаты).
    4. Спроецировать на горизонтальную ось (обнулить вторую координату).

    Создавай через np.array. Здесь не нужны тригонометрические функции:
    для 90 градусов cos = 0, sin = 1.
    Формат: return scale, rotation, reflection, projection.
    """
    scale = np.array([[2, 0], [0,1]])
    rotation = np.array([[0, -1], [1, 0]])
    reflection = np.array([[-1, 0], [0, 1]])
    projection = np.array([[1, 0], [0, 0]])

    return scale, rotation, reflection, projection


def task_2_apply(points: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """Примени matrix к каждой точке, верни новый массив формы (2, N).

    ВАЖНО: здесь каждая точка записана СТОЛБЦОМ, как в лекции.
    points.shape == (2, N), matrix.shape == (2, 2).
    Первая строка points содержит все горизонтальные координаты,
    вторая — вертикальные. points[:, 0] — первая точка.

    Например: points = [[1, 3], [2, 4]] означает точки (1, 2) и (3, 4).
    Используй одно матричное умножение @, без циклов и .T.
    Определи порядок множителей по правилу (2, 2) @ (2, N).
    Входы не менять. task_1_matrices здесь вызывать не нужно.
    """
    return matrix@points


def task_3_pipeline(points, first, second, bias) -> np.ndarray:
    """Преобразуй переданные точки в три последовательных шага.

    Все входные данные уже переданы функции:
    - points — исходные точки. Как в задании 2, каждая точка занимает столбец:
      первая строка содержит все x, вторая — все y. Форма массива (2, N).
    - first — матрица первого преобразования, форма (2, 2).
    - second — матрица второго преобразования, форма (2, 2).
    - bias — сдвиг: [[dx], [dy]], форма (2, 1).

    Что нужно сделать:
    1. Примени first к исходным точкам, как матрицу в задании 2.
    2. Примени second К РЕЗУЛЬТАТУ первого шага.
    3. Прибавь bias к результату второго шага: к каждому x добавь dx,
       к каждому y добавь dy. Например, [[3], [-2]] означает вправо на 3,
       вниз на 2. Достаточно сложить массив точек со столбцом bias:
       NumPy сам прибавит этот столбец к каждой точке.

    Например, если first растягивает, а second поворачивает, сначала
    растяни точки, затем поверни уже растянутые точки, затем сдвинь их.
    Конкретные матрицы и сдвиг бери из аргументов, не задавай их сам.

    Верни только конечные координаты — новый ndarray формы (2, N).
    Используй @ и +. Можно записать каждый шаг отдельной строкой.
    Входные массивы не меняй. Рисовать и вызывать функции 1 и 2 не нужно.
    """
    res_1 = first@points
    res_2 = second@res_1
    result = res_2+bias
    return result



# ======================= Готовая инфраструктура =======================
def references() -> tuple:
    return (
        np.array([[2, 0], [0, 1]]),
        np.array([[0, -1], [1, 0]]),
        np.array([[-1, 0], [0, 1]]),
        np.array([[1, 0], [0, 0]]),
    )


def check_task_1() -> None:
    result = task_1_matrices()
    assert isinstance(result, tuple) and len(result) == 4, "Верни четыре матрицы"
    for number, (matrix, expected) in enumerate(zip(result, references()), 1):
        assert isinstance(matrix, np.ndarray), f"Матрица {number}: нужен ndarray"
        assert matrix.shape == (2, 2), f"Матрица {number}: нужна форма (2, 2)"
        np.testing.assert_array_equal(matrix, expected, err_msg=f"Матрица {number}")


def check_task_2() -> None:
    for points in (np.array([[2.0], [1.0]]), np.array([[1.0, 3.0, -2.0], [2.0, 4.0, 5.0]])):
        for matrix in references():
            before_points, before_matrix = points.copy(), matrix.copy()
            result = task_2_apply(points, matrix)
            assert isinstance(result, np.ndarray) and result.shape == points.shape
            np.testing.assert_allclose(result, before_matrix @ before_points)
            np.testing.assert_array_equal(points, before_points)
            np.testing.assert_array_equal(matrix, before_matrix)


def check_task_3() -> None:
    scale, rotation, _, _ = references()
    for points in (np.zeros((2, 1)), np.array([[2.0, -1.0, 3.0], [1.0, 4.0, -2.0]])):
        for first, second in ((scale, rotation), (rotation, scale)):
            for bias in (np.zeros((2, 1)), np.array([[3.0], [-2.0]])):
                args = (points.copy(), first.copy(), second.copy(), bias.copy())
                before = tuple(value.copy() for value in args)
                result = task_3_pipeline(*args)
                assert isinstance(result, np.ndarray) and result.shape == points.shape
                np.testing.assert_allclose(result, second @ (first @ points) + bias)
                for value, original in zip(args, before):
                    np.testing.assert_array_equal(value, original, err_msg="Вход изменился")


def draw_grid(ax, points, title) -> None:
    grid = points.reshape(2, 5, 5)
    for index in range(5):
        ax.plot(grid[0, index, :], grid[1, index, :], color="steelblue", alpha=0.7)
        ax.plot(grid[0, :, index], grid[1, :, index], color="steelblue", alpha=0.7)
    ax.scatter(points[0], points[1], s=12, color="steelblue")
    ax.axhline(0, color="gray", linewidth=0.6)
    ax.axvline(0, color="gray", linewidth=0.6)
    ax.set(title=title, xlabel="x₁", ylabel="x₂", xlim=(-5, 6), ylim=(-7, 5))
    ax.set_aspect("equal")
    ax.grid(alpha=0.15)


def save_pictures(passed) -> None:
    points = np.array([(x, y) for y in range(-2, 3) for x in range(-2, 3)], dtype=float).T
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if {1, 2}.issubset(passed):
        fig, axes = plt.subplots(2, 3, figsize=(12, 8))
        try:
            draw_grid(axes.flat[0], points, "Исходная сетка")
            titles = ["Растяжение по x₁ × 2", "Поворот на 90°", "Отражение", "Проекция на x₁"]
            for ax, matrix, title in zip(list(axes.flat)[1:], task_1_matrices(), titles):
                draw_grid(ax, task_2_apply(points.copy(), matrix), title)
            axes.flat[5].set_visible(False)
            fig.tight_layout()
            path = OUTPUT / "transformations.png"
            fig.savefig(path, dpi=140, bbox_inches="tight")
            print(f"Сохранён рисунок: {path}")
        finally:
            plt.close(fig)
    if 3 in passed:
        scale, rotation, _, _ = references()
        zero, bias = np.zeros((2, 1)), np.array([[3.0], [-2.0]])
        cases = [
            (scale, rotation, zero, "Растянуть → повернуть"),
            (rotation, scale, zero, "Повернуть → растянуть"),
            (scale, rotation, bias, "Растянуть → повернуть → сдвинуть"),
        ]
        fig, axes = plt.subplots(1, 3, figsize=(12, 5))
        try:
            for ax, (first, second, shift, title) in zip(axes, cases):
                draw_grid(ax, task_3_pipeline(points.copy(), first, second, shift), title)
            fig.tight_layout()
            path = OUTPUT / "composition.png"
            fig.savefig(path, dpi=140, bbox_inches="tight")
            print(f"Сохранён рисунок: {path}")
        finally:
            plt.close(fig)


def main() -> None:
    passed = set()
    checks = [
        ("Матрицы", check_task_1),
        ("Преобразование точек", check_task_2),
        ("Порядок действий и сдвиг", check_task_3),
    ]
    for number, (title, check) in enumerate(checks, 1):
        try:
            check()
        except NotImplementedError:
            print(f"{number}/3 — ещё не решено: {title}")
        except Exception as error:
            print(f"{number}/3 ОШИБКА: {title}: {type(error).__name__}: {error}")
        else:
            passed.add(number)
            print(f"{number}/3 OK: {title}")
    print(f"\nПройдено заданий: {len(passed)}/3.")
    save_pictures(passed)


if __name__ == "__main__":
    main()
