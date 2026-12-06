"""Занятие 16: короткая практика, три задания.

Запуск: .venv/bin/python exercises/block_01_math/lesson_16.py
Условия: docs/ПРАКТИКА_16_НОРМЫ.md
Входы не менять. Ниже заданий запуск, сохранение графика и проверки уже готовы.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUTPUT = Path(__file__).resolve().parents[1] / "outputs" / "lesson_16"


def task_1_norms(x: np.ndarray) -> tuple:
    """Верни четыре числа: (l1_manual, l2_manual, l1_numpy, l2_numpy).

    x — непустой одномерный массив float64 с конечными небольшими числами.
    Первые две нормы посчитай обычным циклом Python:
    L1 — сумма модулей, L2 — корень из суммы квадратов.
    Модуль числа: abs(value); корень из суммы: total ** 0.5.
    Здесь без np.sum, np.abs и np.linalg.norm.

    Вторые две нормы посчитай через np.linalg.norm с нужным ord.
    Вход x не меняй. Не подставляй ответы для конкретного примера.
    """
    l1_manual = 0
    for i in range(len(x)):
        l1_manual+=abs(x[i])
    l2_manual = 0
    for i in range(len(x)):
        l2_manual+=(x[i]**2)
    l2_manual=np.sqrt(l2_manual)
    # l1_manual = np.abs(x).sum()
    # l2_manual = np.sqrt(np.sum(x**2))
    l1_numpy = np.linalg.norm(x, ord=1)
    l2_numpy = np.linalg.norm(x, ord=2)
    return l1_manual, l2_manual, l1_numpy, l2_numpy


def task_2_normalize(x: np.ndarray) -> np.ndarray:
    """Верни новый вектор того же направления, с L2-нормой 1.

    x — непустой одномерный массив float64 с конечными небольшими числами.
    Используй np.linalg.norm; функция из задания 1 здесь не нужна.
    Если норма равна нулю, подними ValueError с любым понятным сообщением.
    Вход x не меняй. Возвращать саму длину не нужно, только массив.
    """
    norm = np.linalg.norm(x, ord=2)
    if norm==0:
        raise ValueError("анлак норма ноль")
    return x/norm



def task_3_plot(ax, diamond: np.ndarray, circle: np.ndarray) -> None:
    """Нарисуй на переданных осях ax две границы единичных шаров.

    Точки уже подготовлены: diamond — L1, circle — L2.
    Каждый массив формы (N, 2): первый столбец — x, второй — y.
    Нарисуй каждую фигуру через ax.plot(x_values, y_values, label=...).
    Подпиши линии 'L1' и 'L2', затем вызови ax.legend().

    ax.plot соединяет переданные точки линией; label задаёт имя линии.
    ax.legend() показывает эти имена. Столбцы выбирай индексацией массива.
    Не создавай новую фигуру: ax уже готов. Сохранение и оформление — ниже.
    Возвращать ничего не нужно.
    """
    ax.plot(diamond[:, 0], diamond[:, 1], label='L1')
    ax.plot(circle[:, 0], circle[:, 1], label='L2')
    ax.legend()


# ======================= Готовая инфраструктура =======================
def check_norms() -> None:
    for values in ([3.0, -4.0], [-2.0, 0.0, 5.0], [0.0, 0.0], [1.5]):
        x = np.array(values)
        before = x.copy()
        answer = task_1_norms(x)
        assert isinstance(answer, tuple) and len(answer) == 4, "Нужна пара норм дважды"
        l1 = np.linalg.norm(x, ord=1)
        l2 = np.linalg.norm(x, ord=2)
        np.testing.assert_allclose(answer, [l1, l2, l1, l2])
        np.testing.assert_array_equal(x, before, err_msg="Вход x изменился")
    print("  Для [3, -4]: L1 = 7, L2 = 5 — оба способа совпали.")


def check_normalize() -> None:
    for values in ([3.0, 4.0], [-2.0, 0.0, 5.0], [-7.0]):
        x = np.array(values)
        before = x.copy()
        result = task_2_normalize(x)
        assert isinstance(result, np.ndarray), "Верни массив"
        assert result.shape == x.shape, "Форма должна сохраниться"
        np.testing.assert_allclose(np.linalg.norm(result), 1.0)
        np.testing.assert_allclose(result, before / np.linalg.norm(before))
        np.testing.assert_array_equal(x, before, err_msg="Вход x изменился")
    zero = np.zeros(3)
    try:
        task_2_normalize(zero)
    except ValueError:
        pass
    else:
        raise AssertionError("Для нулевого вектора нужен ValueError")
    np.testing.assert_array_equal(zero, np.zeros(3))
    print("  Длина стала 1, направление сохранено; нулевой вектор обработан.")


def check_plot() -> None:
    diamond = np.array([[1.0, 0.0], [0.0, 1.0], [-1.0, 0.0], [0.0, -1.0], [1.0, 0.0]])
    angles = np.linspace(0, 2 * np.pi, 361)
    circle = np.column_stack((np.cos(angles), np.sin(angles)))
    original = (diamond.copy(), circle.copy())
    fig, ax = plt.subplots(figsize=(6, 6))
    try:
        task_3_plot(ax, diamond, circle)
        assert len(ax.lines) == 2, "Нарисуй ровно две линии через ax.plot"
        for label, expected in zip(("L1", "L2"), original):
            lines = [line for line in ax.lines if line.get_label() == label]
            assert len(lines) == 1, f"Нужна одна линия с label='{label}'"
            np.testing.assert_allclose(lines[0].get_xdata(), expected[:, 0])
            np.testing.assert_allclose(lines[0].get_ydata(), expected[:, 1])
        assert ax.get_legend() is not None, "Добавь ax.legend()"
        np.testing.assert_array_equal(diamond, original[0])
        np.testing.assert_array_equal(circle, original[1])
        ax.set(xlabel="x₁", ylabel="x₂", title="Границы единичных шаров L1 и L2")
        ax.set_aspect("equal")
        ax.grid(alpha=0.25)
        fig.tight_layout()
        OUTPUT.mkdir(parents=True, exist_ok=True)
        path = OUTPUT / "unit_balls.png"
        fig.savefig(path, dpi=140, bbox_inches="tight")
        print(f"  График сохранён: {path}")
    finally:
        plt.close(fig)


def main() -> None:
    passed = 0
    for number, check in enumerate((check_norms, check_normalize, check_plot), 1):
        try:
            check()
        except NotImplementedError:
            print(f"{number}/3 — ещё не решено")
        except Exception as error:
            print(f"{number}/3 ОШИБКА: {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"{number}/3 — OK")
    print(f"\nПройдено: {passed}/3. После проверок обсудим рисунок двумя вопросами.")


if __name__ == "__main__":
    main()
