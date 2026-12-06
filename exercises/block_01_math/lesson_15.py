"""Занятие 15: скаляры, векторы, матрицы и тензоры.

Условия и памятка: docs/ПРАКТИКА_15_ТЕНЗОРЫ.md.
Запуск из корня проекта: .venv/bin/python exercises/block_01_math/lesson_15.py
В каждой функции верни (result, order): массив/скаляр и его порядок целым числом.
Входные массивы не меняй. Код под разделителем проверок уже готов.
"""

import numpy as np


def task_01_scalar() -> tuple:
    """1. Создай скалярный NumPy-массив со значением 7.
    Не Python int и не вектор из одного элемента.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    a = np.array(7)
    return a, 0


def task_02_vector() -> tuple:
    """2. Создай одномерный массив с компонентами 3, 15, 2 в этом порядке.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """

    # TODO: напиши решение и замени raise на return result, order.
    return np.array([3, 15, 2]),1

def task_03_matrix() -> tuple:
    """3. Создай матрицу: первая строка 1, 2, 3; вторая строка 4, 5, 6.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return np.array([[1,2,3], [4,5, 6]]), 2


def task_04_tensor_3() -> tuple:
    """4. Создай массив нулей: 2 дня, в каждом 4 заказа, у каждого 3 признака.
    Оси должны идти именно в этом порядке.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return np.zeros(shape=(2, 4, 3)), 3


def task_05_tensor_4() -> tuple:
    """5. Создай массив нулей: 2 изображения, 3 канала, высота 4, ширина 5.
    Оси должны идти именно в этом порядке.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return np.zeros(shape=(2, 3, 4, 5)), 4


def task_06_row_vector(x: np.ndarray) -> tuple:
    """6. Дан x формы (3,). Преврати его в вектор-строку формы (1, 3).
    Порядок значений сохрани.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return x.reshape(1,3), 2

def task_07_column_vector(x: np.ndarray) -> tuple:
    """7. Дан x формы (3,). Преврати его в вектор-столбец формы (3, 1).
    Порядок значений сохрани.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return x.reshape((3, 1)), 2


def task_08_reshape(x: np.ndarray) -> tuple:
    """8. Дан x = [1, 2, 3, 4, 5, 6]. Получи матрицу формы (2, 3).
    Заполняй последовательно по строкам: сначала первая, затем вторая.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return x.reshape((2, 3)), 2


def task_09_transpose(matrix: np.ndarray) -> tuple:
    """9. Дана матрица формы (2, 3). Транспонируй её через .T.
    Строки исходной матрицы должны стать столбцами результата.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return matrix.T, 2


def task_10_transpose_vector(x: np.ndarray) -> tuple:
    """10. Дан одномерный x формы (3,). Примени .T и верни результат.
    Сначала подумай: изменятся ли форма и порядок?

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return(x.T), 1


def task_11_select_row(matrix: np.ndarray) -> tuple:
    """11. Дана матрица [[1, 2, 3], [4, 5, 6]]. Возьми её вторую строку.
    Результат должен быть одномерным массивом; используй индексацию.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return matrix[1], 1


def task_12_select_column(matrix: np.ndarray) -> tuple:
    """12. Дана матрица [[1, 2, 3], [4, 5, 6]]. Возьми её второй столбец.
    Результат должен быть одномерным массивом; используй индексацию.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    return matrix.T[1], 1


def task_13_select_scalar(matrix: np.ndarray) -> tuple:
    """13. Дана матрица [[1, 2, 3], [4, 5, 6]]. Возьми элемент X₂₃.
    Это математические индексы, которые начинаются с 1.
    Используй индексацию. Здесь можно вернуть скаляр NumPy, без np.array.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    # TODO: напиши решение и замени raise на return result, order.
    return matrix[1][2], 0

def task_14_reshape_3(x: np.ndarray) -> tuple:
    """14. Дан одномерный массив из 24 последовательных чисел.
    Представь его как 2 группы по 3 объекта с 4 признаками.
    Используй reshape, сохрани последовательность значений.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    return x.reshape(2,3,4), 3


def task_15_flatten_images(images: np.ndarray) -> tuple:
    """15. Даны 2 изображения: форма (2, 3, 2, 2), оси: объект, канал, высота, ширина.
    Через reshape получи таблицу: одна строка на изображение,
    все его значения — в столбцах этой строки, в исходной последовательности.
    Число столбцов определи сам. Изображения не перемешивай.

    Верни (result, order). Порядок укажи числом, определив его сам.
    """
    return images.reshape(2, 12), 2


# ==================== Готовые проверки: ниже менять не нужно ====================
def main() -> None:
    vector = np.array([3, 15, 2])
    sequence = np.arange(1, 7)
    matrix = np.array([[1, 2, 3], [4, 5, 6]])
    long_sequence = np.arange(24)
    images = np.arange(24).reshape(2, 3, 2, 2)
    cases = [
        (task_01_scalar, (), np.array(7)),
        (task_02_vector, (), vector),
        (task_03_matrix, (), matrix),
        (task_04_tensor_3, (), np.zeros((2, 4, 3))),
        (task_05_tensor_4, (), np.zeros((2, 3, 4, 5))),
        (task_06_row_vector, (vector,), np.array([[3, 15, 2]])),
        (task_07_column_vector, (vector,), np.array([[3], [15], [2]])),
        (task_08_reshape, (sequence,), matrix),
        (task_09_transpose, (matrix,), np.array([[1, 4], [2, 5], [3, 6]])),
        (task_10_transpose_vector, (vector,), vector),
        (task_11_select_row, (matrix,), np.array([4, 5, 6])),
        (task_12_select_column, (matrix,), np.array([2, 5])),
        (task_13_select_scalar, (matrix,), np.array(6)),
        (task_14_reshape_3, (long_sequence,), long_sequence.reshape(2, 3, 4)),
        (task_15_flatten_images, (images,), np.arange(24).reshape(2, 12)),
    ]
    passed = 0
    pending = 0
    for number, (function, inputs, expected) in enumerate(cases, 1):
        arguments = tuple(value.copy() for value in inputs)
        before = tuple(value.copy() for value in arguments)
        try:
            answer = function(*arguments)
            assert isinstance(answer, tuple) and len(answer) == 2, (
                "Верни пару: return result, order"
            )
            result, order = answer
            if number == 13:
                assert isinstance(result, (np.ndarray, np.generic)), (
                    "Используй индексацию исходного NumPy-массива"
                )
            else:
                assert isinstance(result, np.ndarray), "result должен быть ndarray"
            actual = np.asarray(result)
            assert actual.shape == expected.shape, (
                f"Форма: {actual.shape}; ожидается {expected.shape}"
            )
            np.testing.assert_array_equal(actual, expected)
            assert type(order) is int, "order — обычное целое число Python"
            assert order == expected.ndim, f"Проверь порядок: ты указал {order}"
            for old, new in zip(before, arguments):
                np.testing.assert_array_equal(new, old, err_msg="Вход менять нельзя")
            passed += 1
            print(
                f"{number:02d}/15 OK: shape={actual.shape}, "
                f"порядок={order}, элементов={actual.size}"
            )
        except NotImplementedError:
            pending += 1
            print(f"{number:02d}/15 — ещё не решено")
        except Exception as error:
            print(f"{number:02d}/15 ОШИБКА: {type(error).__name__}: {error}")
    print(f"\nПройдено: {passed}/15. Не решено: {pending}. Ошибок: {15 - passed - pending}.")


if __name__ == "__main__":
    main()
