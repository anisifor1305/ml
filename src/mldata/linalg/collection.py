"""Готовая загрузка учебной коллекции; алгоритмов поиска здесь нет."""

import json

import numpy as np


def load_collection(path, eps):
    items = json.loads(path.read_text(encoding="utf-8"))["items"]
    ids = [item["id"] for item in items]
    vectors = np.array([item["vector"] for item in items], dtype=np.float64)
    if not ids or len(ids) != len(set(ids)) or not all(isinstance(x, str) for x in ids):
        raise ValueError("Нужны непустая коллекция и уникальные строковые id")
    if vectors.ndim != 2 or vectors.shape[1] == 0 or not np.isfinite(vectors).all():
        raise ValueError("Некорректная таблица векторов")
    if (np.linalg.norm(vectors, axis=1) < eps).any():
        raise ValueError("В коллекции слишком короткий вектор")
    return ids, vectors
