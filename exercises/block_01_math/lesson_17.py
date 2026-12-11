"""Занятие 17: три задания, по одной итоговой проверке на каждое.

Условия: docs/ПРАКТИКА_17_КОСИНУС.md
Запуск: .venv/bin/python exercises/block_01_math/lesson_17.py
"""

import numpy as np

EPS = 1e-12


def task_1_dot(a: np.ndarray, b: np.ndarray) -> tuple:
    """Верни (dot_manual, dot_numpy) — скалярное произведение двумя способами.

    Входы — непустые одномерные float64-массивы одинаковой длины.
    Все числа конечные и небольшие. Входы не менять.

    manual: обычным циклом складывай произведения соответствующих элементов.
    В ручной части используй индексацию, len, арифметику; без функций NumPy.
    numpy: используй np.dot(a, b).
    """
    pr = 0
    for i in range(len(a)):
        pr += a[i] * b[i]
    return pr, np.dot(a, b)


def task_2_cosine(a: np.ndarray, b: np.ndarray) -> tuple:
    """Верни (cosine_manual, cosine_numpy) — косинус угла двумя способами.

    Входы такие же, как в задании 1. Входы не менять.
    Формула: произведение / (L2-длина a * L2-длина b).

    manual: циклом накопи произведение и две суммы квадратов.
    Корень — через ** 0.5. В этой части без функций NumPy.
    numpy: используй np.dot и np.linalg.norm.
    Не нужно вызывать task_1_dot: это задание можно делать независимо.

    Если хотя бы одна длина меньше EPS, подними ValueError до деления.
    EPS уже задан выше: это порог для слишком коротких векторов.
    """

    pr = 0
    ssquarea = 0
    ssquareb = 0
    for i in range(len(a)):
        pr += a[i] * b[i]
        ssquarea += a[i] ** 2
        ssquareb += b[i] ** 2
    if ssquarea**0.5 < EPS or ssquareb**0.5 < EPS:
        raise ValueError("Длина вектора маленькая")
    return (pr / (ssquarea**0.5 * ssquareb**0.5)), (
        np.dot(a, b) / (np.linalg.norm(a, ord=2) * np.linalg.norm(b, ord=2))
    )


def task_3_search(query: np.ndarray, candidates: list) -> int:
    """Верни индекс кандидата с наибольшим косинусом относительно query.

    query — вектор запроса. candidates — непустой список векторов той же длины.
    Все векторы имеют L2-длину >= EPS. Входы не менять.
    Индексы начинаются с 0. При одинаковых оценках выбирай первого.

    Пройди по кандидатам циклом. Используй task_2_cosine:
    она возвращает пару чисел, второе можно получить через [1].
    Запоминай лучший косинус и индекс. Начальный лучший косинус можно
    задать как -2: допустимые значения лежат между -1 и 1.
    enumerate(candidates) даёт на каждом шаге пару: индекс, вектор.

    Сортировка и матричное умножение здесь не нужны.
    Возвращай только индекс, не сам вектор и не оценку.
    """
    best_cousine = -1
    best_vec_idx = 0
    for i in range(0, len(candidates)):
        cousine = task_2_cosine(candidates[i], query)
        if cousine[0] > best_cousine:
            best_cousine = cousine[0]
            best_vec_idx = i
    return best_vec_idx


# ======================= Готовые проверки =======================
def check_pair(function, left, right, expected) -> None:
    a, b = np.array(left, dtype=float), np.array(right, dtype=float)
    before_a, before_b = a.copy(), b.copy()
    result = function(a, b)
    assert isinstance(result, tuple) and len(result) == 2, "Верни два числа"
    assert all(np.isscalar(value) for value in result), "Оба результата — числа"
    np.testing.assert_allclose(result, [expected, expected], rtol=1e-10, atol=1e-12)
    np.testing.assert_array_equal(a, before_a, err_msg="Изменился вход a")
    np.testing.assert_array_equal(b, before_b, err_msg="Изменился вход b")


def check_small(left, right) -> None:
    a, b = np.array(left, dtype=float), np.array(right, dtype=float)
    before_a, before_b = a.copy(), b.copy()
    try:
        task_2_cosine(a, b)
    except ValueError:
        pass
    else:
        raise AssertionError("Для слишком короткого вектора нужен ValueError")
    np.testing.assert_array_equal(a, before_a)
    np.testing.assert_array_equal(b, before_b)


def check_search(query_values, candidate_values, expected) -> None:
    query = np.array(query_values, dtype=float)
    candidates = [np.array(values, dtype=float) for values in candidate_values]
    before = [query.copy()] + [candidate.copy() for candidate in candidates]
    index = task_3_search(query, candidates)
    assert isinstance(index, (int, np.integer)), "Верни целочисленный индекс"
    assert index == expected, f"Получен индекс {index}, ожидается {expected}"
    for value, original in zip([query] + candidates, before):
        np.testing.assert_array_equal(value, original, err_msg="Изменился вход")


def check_task_1() -> None:
    check_pair(task_1_dot, [1, 2], [3, 4], 11)
    check_pair(task_1_dot, [-2, 0, 3], [4, 5, -1], -11)
    check_pair(task_1_dot, [1, 1], [1, -1], 0)


def check_task_2() -> None:
    check_pair(task_2_cosine, [3, 4], [6, 8], 1)
    check_pair(task_2_cosine, [1, 0], [1, 1], 2**-0.5)
    check_pair(task_2_cosine, [1, -2, 3], [-2, 4, -6], -1)
    check_small([0, 0], [1, 0])
    check_small([1, 0], [0, 1e-14])


def check_task_3() -> None:
    check_search([1, 0], [[0, 1], [10, 0], [1, 1]], 1)
    check_search([1, 0], [[-1, 0], [-1, 1], [-2, 2]], 1)


def main() -> None:
    checks = [
        ("Скалярное произведение", check_task_1),
        ("Косинус угла", check_task_2),
        ("Поиск похожего вектора", check_task_3),
    ]
    passed = 0
    for number, (title, check) in enumerate(checks, 1):
        try:
            check()
        except NotImplementedError:
            print(f"{number}/3 — ещё не решено: {title}")
        except Exception as error:
            print(f"{number}/3 ОШИБКА: {title}: {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"{number}/3 OK: {title}")
    print(f"\nПройдено заданий: {passed}/3.")


if __name__ == "__main__":
    main()
