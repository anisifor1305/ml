"""E03: реализации через NumPy.

Контракты и порядок работы: docs/e03/README.md.
"""

import numpy as np  # noqa: F401 — понадобится в твоих решениях.

EPS = 1e-12
TOL = 1e-10


def dot(a, b):
    """Скалярное произведение двух векторов одинаковой длины.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return np.dot(a, b)


def norm_l1(x):
    """Сумма модулей компонент вектора.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return np.linalg.norm(x, ord=1)


def norm_l2(x):
    """Корень из суммы квадратов компонент вектора.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return np.linalg.norm(x, ord=2)


def norm_linf(x):
    """Наибольший модуль компоненты вектора.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return np.linalg.norm(x, ord=np.inf)


def cosine_similarity(a, b, eps=EPS):
    """Косинус угла. Если хотя бы одна L2-норма < eps, подними ValueError.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    n1 = np.linalg.norm(a, ord=2)
    n2 = np.linalg.norm(b, ord=2)
    if n1 < eps or n2 < eps:
        raise ValueError("Ошибка")
    return np.dot(a, b) / (n1 * n2)


def cosine_distance(a, b, eps=EPS):
    """Верни 1 минус cosine_similarity. Можно вызвать свою функцию косинуса.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return 1 - cosine_similarity(a, b, eps)


def matmul(a, b):
    """Матричное произведение (m, k) @ (k, n). Верни матрицу (m, n).

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    a = np.array(a)
    b = np.array(b)
    return a @ b


def matvec(matrix, vector):
    """Матрица (m, n) умножается на вектор из n чисел. Верни вектор из m чисел.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    a = np.array(matrix)
    b = np.array(vector)
    return a @ b


def transpose(matrix):
    """Поменяй строки и столбцы: (m, n) → (n, m).

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return np.array(matrix).T


def apply_linear_map(matrix, vector):
    """Верни результат matrix @ vector. Можно переиспользовать свой matvec.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    a = np.array(matrix)
    b = np.array(vector)
    return a @ b


def rank(matrix, tol=TOL):
    """Ранг через np.linalg.matrix_rank(matrix, tol=tol). Верни целое число.

    Входы — списки или ndarray. Для массивного результата верни ndarray.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return np.linalg.matrix_rank(np.array(matrix), tol=tol)
