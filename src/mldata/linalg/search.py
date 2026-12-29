"""E03, этап 4: поиск по коллекции векторов."""

import numpy as np  # noqa: F401 — используй в реализации поиска.

from mldata.linalg import numpy_impl


def top_k(query, ids, vectors, k, eps=1e-12):
    """Верни k результатов: [{"id": строка, "score": float}, ...].

    query: одномерный вектор. vectors: таблица (N, D), строки — объекты.
    ids: список N уникальных строк. query содержит D чисел.
    Все значения конечные; 1 <= k <= N. Входы не менять.
    Используй NumPy-реализацию косинуса из numpy_impl.
    При норме query < eps или любой строки vectors < eps подними ValueError.
    Сортировка: score по убыванию; при равенстве id по алфавиту.
    Верни обычные Python float (не ndarray). Score — косинус угла, не вероятность.
    Сортировку можно выполнить готовым sorted: пример есть в этапе 4.
    """
    res = []
    for i, vector in enumerate(vectors):
        res.append(dict())
        res[-1]["id"] = ids[i]
        res[-1]["score"] = float(
            numpy_impl.cosine_similarity(np.array(query), np.array(vector), eps)
        )
    res = sorted(res, key=lambda x: (-x["score"], x["id"]))
    return res[:k]
