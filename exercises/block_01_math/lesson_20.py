"""Занятие 20: три коротких задания на зависимость и ранг.

Условия: docs/ПРАКТИКА_20_РАНГ.md
Запуск: .venv/bin/python exercises/block_01_math/lesson_20.py
"""

import numpy as np


def task_1_vectors() -> list:
    """Для каждого набора укажи (размерность_оболочки, есть_зависимость).

    Сначала рассуди сам, без NumPy. Зависимость есть, если один из векторов
    можно получить линейной комбинацией остальных.
    Размерность — сколько независимых векторов остаётся после удаления лишних.
    True означает «зависимость есть», False — «все векторы независимы».

    Замени каждый None парой, например (2, False). Это пример формата ответа.
    Наборы:
    1. (1, 2), (3, 6).
    2. (1, 1), (1, -1).
    3. (1, 0, 1), (0, 1, 1), (1, 1, 2).

    Нужен список из трёх пар. Объяснение связи между векторами обсудим устно,
    отдельные формулы или текстовые отчёты писать не нужно.
    """
    return [
        (1, True),  # Набор 1.
        (2, False),  # Набор 2.
        (2, True)
    ]


def task_2_rank(matrix: np.ndarray) -> tuple:
    """Верни (rank, is_full_rank) для переданной матрицы.

    rank — число: np.linalg.matrix_rank(matrix).
    is_full_rank — True, если ранг максимально возможный для этой формы,
    иначе False. Максимально возможный ранг равен min(matrix.shape).
    matrix.shape — (число строк, число столбцов).

    Матрица непустая, двумерная, числа конечные. Вход не меняй.
    Не подставляй готовый ответ: функция должна работать с разными матрицами,
    в том числе прямоугольными и нулевыми.
    """
    rank = np.linalg.matrix_rank(matrix)
    return rank, rank==min(matrix.shape)


def task_3_features(data: np.ndarray) -> tuple:
    """Удали дублирующий признак и сравни ранги до и после удаления.

    Здесь привычная таблица: СТРОКИ — квартиры, СТОЛБЦЫ — признаки.
    У data ровно три столбца:
      0 — площадь;
      1 — удвоенная площадь (дублирует информацию столбца 0);
      2 — число комнат.

    1. Вычисли ранг исходной data через np.linalg.matrix_rank.
    2. Получи новую таблицу без столбца 1. Остальные сохрани в исходном порядке.
       Можно использовать np.delete(data, 1, axis=1): функция возвращает
       новый массив без указанного столбца. axis=1 означает удаление столбца,
       axis=0 означало бы удаление строки. Исходную data она не меняет.
    3. Вычисли ранг полученной таблицы.
    4. Верни (cleaned, rank_before, rank_after).

    Ничего печатать и сохранять не нужно. Вход data не меняй.
    Комнаты могут зависеть от площади или не зависеть — вычисляй ранги
    по реальным входам, не записывай постоянные числа вместо вычислений.
    task_2_rank здесь вызывать не обязательно.
    """
    rank_source = np.linalg.matrix_rank(data)
    data = np.delete(data, 1, axis=1)
    rank_result = np.linalg.matrix_rank(data)
    return data, rank_source, rank_result



# ======================= Готовые проверки =======================
def check_task_1() -> None:
    answers = task_1_vectors()
    expected = [(1, True), (2, False), (2, True)]
    assert isinstance(answers, list) and len(answers) == 3, "Нужен список из трёх пар"
    if any(answer is None for answer in answers):
        raise NotImplementedError("Остались незаполненные ответы")
    for number, (answer, reference) in enumerate(zip(answers, expected), 1):
        assert isinstance(answer, tuple) and len(answer) == 2, f"Набор {number}: нужна пара"
        assert type(answer[1]) is bool, f"Набор {number}: второй ответ — True или False"
        assert answer == reference, f"Набор {number}: проверь размерность и зависимость"


def check_task_2() -> None:
    cases = [
        (np.array([[1.0, 2.0], [2.0, 4.0], [3.0, 6.0]]), 1, False),
        (np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]), 2, True),
        (np.array([[1.0, 0.0, 1.0], [0.0, 1.0, 1.0]]), 2, True),
        (np.zeros((3, 2)), 0, False),
    ]
    for matrix, expected_rank, expected_full in cases:
        before = matrix.copy()
        answer = task_2_rank(matrix)
        assert isinstance(answer, tuple) and len(answer) == 2, "Верни (rank, is_full_rank)"
        rank, full = answer
        assert isinstance(rank, (int, np.integer)), "rank — целое число"
        assert isinstance(full, (bool, np.bool_)), "is_full_rank — булево значение"
        assert rank == expected_rank, f"Форма {matrix.shape}: неверный ранг"
        assert full == expected_full, f"Форма {matrix.shape}: проверь условие полного ранга"
        np.testing.assert_array_equal(matrix, before, err_msg="Вход изменился")


def check_task_3() -> None:
    cases = [
        np.array([[50.0, 100.0, 1.0], [70.0, 140.0, 3.0], [30.0, 60.0, 2.0]]),
        np.array([[20.0, 40.0, 1.0], [40.0, 80.0, 2.0], [60.0, 120.0, 3.0]]),
        np.array([[25.0, 50.0, 2.0], [45.0, 90.0, 1.0], [80.0, 160.0, 4.0], [60.0, 120.0, 3.0]]),
    ]
    for data in cases:
        before = data.copy()
        answer = task_3_features(data)
        assert isinstance(answer, tuple) and len(answer) == 3, (
            "Верни (cleaned, rank_before, rank_after)"
        )
        cleaned, rank_before, rank_after = answer
        assert isinstance(cleaned, np.ndarray), "cleaned — ndarray"
        assert cleaned.shape == (data.shape[0], 2), "Нужно удалить только один столбец"
        np.testing.assert_array_equal(cleaned, before[:, [0, 2]])
        assert rank_before == np.linalg.matrix_rank(before), "Неверный исходный ранг"
        assert rank_after == np.linalg.matrix_rank(cleaned), "Неверный ранг после удаления"
        np.testing.assert_array_equal(data, before, err_msg="Исходная таблица изменилась")
    print("  Дублирующий столбец удалён; ранг не уменьшился, столбцов стало меньше.")


def main() -> None:
    checks = [
        ("Зависимость векторов", check_task_1),
        ("Ранг матрицы", check_task_2),
        ("Таблица признаков", check_task_3),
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
