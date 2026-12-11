"""Занятие 18: три задания, по одной итоговой проверке на каждое.

Условия: docs/ПРАКТИКА_18_МАТРИЦЫ.md
Запуск: .venv/bin/python exercises/block_01_math/lesson_18.py
"""

from time import perf_counter

import numpy as np


def task_1_manual(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Вычисли матричное произведение a и b тремя вложенными циклами.

    Входы — двумерные float64-массивы согласованных форм (m, k) и (k, n).
    Размеры положительные, числа конечные и небольшие. Входы не менять.
    Верни новый массив формы (m, n).

    Формы можно прочитать через a.shape и b.shape.
    Результат подготовь через np.zeros((m, n)).
    Два внешних цикла выбирают строку и столбец результата.
    Внутренний цикл накапливает сумму произведений соответствующих элементов.

    Разрешены np.zeros, shape, индексация и арифметика.
    Здесь без @, np.dot, np.matmul и готовых операций суммирования.
    Дополнительную проверку входных форм писать не нужно.
    """
    m = a.shape[0]
    n = b.shape[1]
    c = np.zeros((m, n))
    for i in range(m):
        for j in range(n):
            for k in range(a.shape[1]):
                c[i][j] += a[i][k] * b[k][j]
    return c


def task_2_numpy(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Верни матричное произведение через @ или np.matmul, без циклов.

    Это самостоятельная функция, task_1_manual здесь вызывать не нужно.
    Входы — согласованные float64-массивы: обычные матрицы или наборы матриц.
    Для набора последние две оси — строки и столбцы.
    NumPy сам обработает наборы: например, (5, 2, 3) @ (3, 4).
    Входы не менять. Поэлементное * для этой задачи не подходит.
    """
    return a @ b


def task_3_shapes() -> list:
    """Замени десять None ответами: форма результата или строка 'error'.

    Это десять коротких примеров ВНУТРИ одного задания.
    Сначала определи формы сам, без запуска NumPy.
    Проверка всех ответов будет одной строкой прогресса: 3/3.
    Среди примеров ровно три несовместимые пары.
    """
    return [
        (2, 4),  # 1. (2, 3) @ (3, 4)
        (1, 1),  # 2. (1, 4) @ (4, 1)
        (4, 4),  # 3. (4, 1) @ (1, 4)
        "error",  # 4. (2, 3) @ (4, 2)
        (3, 5),  # 5. (3, 2) @ (2, 5)
        (5, 2, 4),  # 6. (5, 2, 3) @ (5, 3, 4)
        (5, 2, 4),  # 7. (5, 2, 3) @ (3, 4)
        "error",  # 8. (5, 2, 3) @ (4, 3, 2)
        (3, 3),  # 9. A.T @ A, где A.shape == (2, 3)
        "error",  # 10. (3, 2) @ (3, 4)
    ]


# ======================= Готовая инфраструктура =======================
def check_product(function, cases) -> None:
    rng = np.random.default_rng(42)
    for a_shape, b_shape in cases:
        a, b = rng.normal(size=a_shape), rng.normal(size=b_shape)
        before_a, before_b = a.copy(), b.copy()
        expected = a @ b
        result = function(a, b)
        assert isinstance(result, np.ndarray), "Верни ndarray"
        assert result.shape == expected.shape, (
            f"Для {a_shape} @ {b_shape}: ожидается {expected.shape}, получено {result.shape}"
        )
        np.testing.assert_allclose(result, expected, rtol=1e-10, atol=1e-12)
        np.testing.assert_array_equal(a, before_a, err_msg="Изменился вход a")
        np.testing.assert_array_equal(b, before_b, err_msg="Изменился вход b")


def check_task_1() -> None:
    check_product(
        task_1_manual, [((2, 3), (3, 4)), ((1, 4), (4, 1)), ((4, 1), (1, 3)), ((3, 2), (2, 5))]
    )


def check_task_2() -> None:
    check_product(task_2_numpy, [((2, 3), (3, 4)), ((5, 2, 3), (5, 3, 4)), ((5, 2, 3), (3, 4))])


def check_task_3() -> None:
    expected = [
        (2, 4),
        (1, 1),
        (4, 4),
        "error",
        (3, 5),
        (5, 2, 4),
        (5, 2, 4),
        "error",
        (3, 3),
        "error",
    ]
    answers = task_3_shapes()
    assert isinstance(answers, list) and len(answers) == 10, "Верни список из 10 ответов"
    if any(answer is None for answer in answers):
        raise NotImplementedError("Остались незаполненные формы")
    errors = []
    for number, (answer, reference) in enumerate(zip(answers, expected), 1):
        if answer != reference:
            errors.append(f"пример {number}: получено {answer}, ожидается {reference}")
    assert not errors, "; ".join(errors)


def benchmark() -> None:
    rng = np.random.default_rng(42)
    a, b = rng.normal(size=(48, 48)), rng.normal(size=(48, 48))
    times = []
    for function in (task_1_manual, task_2_numpy):
        function(a, b)  # Предварительный запуск перед замером.
        measurements = []
        for _ in range(3):
            start = perf_counter()
            function(a, b)
            measurements.append(perf_counter() - start)
        times.append(min(measurements))
    print("\nСравнение времени, матрицы 48 × 48 (замер уже готов):")
    print(f"Три цикла: {times[0]:.6f} с; NumPy: {times[1]:.6f} с.")
    if times[1] > 0:
        print(f"Отношение времени циклов к NumPy: {times[0] / times[1]:.1f}.")
    print("Число зависит от компьютера; порога скорости для сдачи нет.")


def main() -> None:
    checks = [
        ("Три цикла", check_task_1),
        ("NumPy", check_task_2),
        ("Согласование форм", check_task_3),
    ]
    passed = set()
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
    if {1, 2}.issubset(passed):
        benchmark()


if __name__ == "__main__":
    main()
