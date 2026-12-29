"""E03: реализации на списках и циклах.

Контракты и порядок работы: docs/e03/README.md.
"""

EPS = 1e-12
TOL = 1e-10


def dot(a, b):
    sumi = 0
    for i in range(len(a)):
        sumi += a[i] * b[i]
    return sumi
    """Скалярное произведение двух векторов одинаковой длины.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """


def norm_l1(x):
    """Сумма модулей компонент вектора.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    sumi = 0
    for i in range(len(x)):
        sumi += abs(x[i])
    return sumi


def norm_l2(x):
    """Корень из суммы квадратов компонент вектора.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    sumi = 0
    for i in range(len(x)):
        sumi += x[i] ** 2
    return (sumi) ** 0.5


def norm_linf(x):
    """Наибольший модуль компоненты вектора.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    max_module = 0
    for i in range(len(x)):
        if abs(x[i]) > max_module:
            max_module = abs(x[i])
    return max_module


def cosine_similarity(a, b, eps=EPS):
    """Косинус угла. Если хотя бы одна L2-норма < eps, подними ValueError.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    l2a = (sum(i**2 for i in a)) ** 0.5
    l2b = (sum(i**2 for i in b)) ** 0.5
    if l2a < eps or l2b < eps:
        raise ValueError("ошибка меньше эпсилона")
    return dot(a, b) / (l2a * l2b)


def cosine_distance(a, b, eps=EPS):
    """Верни 1 минус cosine_similarity. Можно вызвать свою функцию косинуса.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return 1 - cosine_similarity(a, b, eps)


def matmul(a, b):
    """Матричное произведение (m, k) @ (k, n). Верни матрицу (m, n).

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    m = len(a)
    n = len(b[0])
    arr = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for k in range(0, len(a[0])):
                arr[i][j] += a[i][k] * b[k][j]
    return arr


def matvec(matrix, vector):
    m = len(matrix)
    arr = [0] * m
    for i in range(m):
        for k in range(0, len(matrix[0])):
            arr[i] += matrix[i][k] * vector[k]
    return arr


def transpose(matrix):
    m = len(matrix)
    n = len(matrix[0])
    newm = [[0] * m for i in range(n)]
    for i in range(0, m):
        for j in range(0, n):
            newm[j][i] = matrix[i][j]
    return newm


def apply_linear_map(matrix, vector):
    """Верни результат matrix @ vector. Можно переиспользовать свой matvec.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    return matvec(matrix, vector)


def rank_by_row_reduction(matrix, tol=TOL):
    """Найди ранг исключением по строкам. Алгоритм подробно разобран в этапе 2.

    Векторы и матрицы — списки; результат тоже список, если это не число.
    Входы не менять. Условия корректных входов описаны в README.
    """
    mat_edit = [row[:] for row in matrix]
    i = 0
    for cur_st in range(len(matrix[0])):
        pivot_row = None
        for row in range(i, len(mat_edit)):
            if abs(mat_edit[row][cur_st]) > tol:
                if pivot_row is None or abs(mat_edit[row][cur_st]) > abs(
                    mat_edit[pivot_row][cur_st]
                ):
                    pivot_row = row

        if pivot_row is None:
            continue

        mat_edit[i], mat_edit[pivot_row] = mat_edit[pivot_row], mat_edit[i]
        for j in range(i + 1, len(matrix)):
            mnoj = (-1) * (mat_edit[j][cur_st] / mat_edit[i][cur_st])
            for k in range(cur_st, len(matrix[0])):
                mat_edit[j][k] = mat_edit[j][k] + mat_edit[i][k] * mnoj
            mat_edit[j][cur_st] = 0.0

        i += 1
        if i == len(matrix):
            break

    rank = 0
    for i in range(len(matrix)):
        fl = True
        for j in range(len(matrix[0])):
            if abs(mat_edit[i][j]) > tol:
                fl = False
        if not fl:
            rank += 1
    return rank
