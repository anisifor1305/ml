"""E03, этап 4. Схемы, загрузка и запуск готовы; реализуй POST /similar.

Запуск: .venv/bin/python exercises/engineering/e03_service.py
Адрес по умолчанию: http://127.0.0.1:8003/docs
"""

import logging
import math
import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException  # noqa: F401 — нужен в similar.
from pydantic import BaseModel, Field, FiniteFloat

from mldata.linalg.collection import load_collection
from mldata.linalg.search import top_k  # noqa: F401 — вызови из similar.

ROOT = Path(__file__).resolve().parents[2]
LOGGER = logging.getLogger("e03")


class SimilarRequest(BaseModel):
    vector: list[FiniteFloat] = Field(min_length=1, max_length=4096)
    k: int = Field(default=3, ge=1, le=100)


class Neighbor(BaseModel):
    id: str
    score: FiniteFloat


class SimilarResponse(BaseModel):
    results: list[Neighbor]


@asynccontextmanager
async def lifespan(app):
    eps = float(os.getenv("E03_EPS", "1e-12"))
    if not math.isfinite(eps) or eps <= 0:
        raise ValueError("E03_EPS должен быть положительным конечным числом")
    path = Path(
        os.getenv(
            "E03_COLLECTION_PATH", str(ROOT / "exercises" / "engineering" / "e03" / "vectors.json")
        )
    )
    ids, vectors = load_collection(path, eps)
    app.state.ids, app.state.vectors, app.state.eps = ids, vectors, eps
    LOGGER.info("Загружено %d векторов, размерность %d", len(ids), vectors.shape[1])
    yield


app = FastAPI(title="E03: поиск по векторам", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/similar", response_model=SimilarResponse)
def similar(request: SimilarRequest):
    """Проверь запрос, вызови top_k и верни {"results": список_соседей}.

    Коллекция уже в app.state.ids и app.state.vectors; порог — app.state.eps.
    Если длина списка request.vector не совпадает с числом столбцов коллекции
    или request.k больше числа объектов — HTTPException(422, detail=...).
    ValueError из top_k (слишком малая норма) преобразуй в HTTPException 422.
    Схемы выше уже проверяют пустой вектор, конечность чисел и k >= 1.
    Другие ошибки не маскируй под ошибки запроса.
    """
    if len(request.vector) != app.state.vectors.shape[1] or request.k > len(app.state.ids):
        raise HTTPException(422, detail="ошибка")
    try:
        res = top_k(request.vector, app.state.ids, app.state.vectors, request.k, eps=app.state.eps)
        return {"results": res}
    except ValueError:
        raise HTTPException(422, detail="ошибка")


if __name__ == "__main__":
    import uvicorn

    logging.basicConfig(level=logging.INFO)
    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("E03_PORT", "8003")))
