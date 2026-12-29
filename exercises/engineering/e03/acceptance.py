"""Готовые проверки E03. Их запускает e03_check.py; менять не требуется."""

import copy
import json
import os
import subprocess
from dataclasses import dataclass, field
from functools import partial
from pathlib import Path
from typing import Callable

import httpx
import numpy as np
from fastapi.testclient import TestClient

from exercises.engineering import e03_service
from mldata.docker_runtime import find_docker
from mldata.linalg import manual, numpy_impl, search

ROOT = Path(__file__).resolve().parents[3]
OUTPUT = ROOT / "exercises" / "outputs" / "e03"


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=1e-10)


def unchanged(function, *args, **kwargs):
    before = copy.deepcopy(args)
    try:
        return function(*args, **kwargs)
    finally:
        for old, new in zip(before, args):
            np.testing.assert_array_equal(old, new, err_msg="Изменился вход")


def raises(error_type, function, *args, **kwargs):
    try:
        function(*args, **kwargs)
    except error_type:
        return
    raise AssertionError(f"Ожидалась ошибка {error_type.__name__}")


def stage_3():
    path = OUTPUT / "analysis.json"
    if not path.is_file():
        raise NotImplementedError("Сначала запусти e03_analysis.py после этапов 1–2")
    report = json.loads(path.read_text())
    assert report["size"] == 500, "Обязательный замер — 500 × 500"
    assert report["max_abs_error"] <= 1e-10, "Результаты расходятся"
    assert report["manual_seconds"] > 0 and report["numpy_seconds"] > 0
    assert report["small_vector_rejected"] is True
    assert (OUTPUT / "unit_balls.png").is_file(), "Нужен рисунок трёх единичных шаров"
    analysis = (ROOT / "docs/e03/ANALYSIS.md").read_text()
    assert "TODO" not in analysis, "Заполни три коротких вывода в ANALYSIS.md"


def docker_ready():
    docker = find_docker()
    if docker is None:
        raise NotImplementedError("Docker не найден: этапы 5–6 потребуют Docker Desktop")
    subprocess.run([docker, "info"], check=True, capture_output=True, timeout=15)
    return docker


def stage_5():
    docker = docker_ready()
    compose = [docker, "compose", "-f", str(ROOT / "infra/e03/compose.yaml")]
    result = subprocess.run(
        compose + ["ps", "--status", "running", "-q", "similar"],
        check=True,
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert result.stdout.strip(), "Сервис compose не запущен"
    base = os.getenv("E03_URL", "http://127.0.0.1:8003")
    with httpx.Client(base_url=base, timeout=10) as client:
        assert client.get("/health").json() == {"status": "ok"}
        response = client.post("/similar", json={"vector": [1, 0, 0], "k": 3})
        assert response.status_code == 200, response.text
        assert [x["id"] for x in response.json()["results"]] == ["right", "right_far", "diagonal"]


def stage_6():
    docker = docker_ready()
    path = OUTPUT / "docker_report.json"
    if not path.is_file():
        raise NotImplementedError("Сначала собери два образа и запусти e03_docker_report.py")
    report = json.loads(path.read_text())
    assert report["reduction_percent"] >= 30, "Нужно сокращение размера минимум на 30%"
    for key in ("baseline", "optimized"):
        row = report[key]
        actual = json.loads(
            subprocess.check_output([docker, "image", "inspect", row["id"]], text=True, timeout=15)
        )[0]
        assert actual["Size"] == row["bytes"], "Пересними отчёт после изменения образов"
        assert row["history"], "В отчёте отсутствует история слоёв"
    results = (ROOT / "docs/e03/RESULTS.md").read_text()
    assert "TODO" not in results, "Заполни таблицу размеров и выводы в RESULTS.md"
    stage_5()  # Уменьшенный образ обязан сохранять работу сервиса.


@dataclass
class Case:
    title: str
    check: Callable


@dataclass
class FunctionReport:
    name: str
    passed: int = 0
    failures: list = field(default_factory=list)
    pending: list = field(default_factory=list)
    total: int = 0

    @property
    def ok(self):
        return self.passed == self.total and self.total > 0


def run_cases(name, cases):
    """Каждый случай выполняется независимо; результат относится к одной функции."""
    report = FunctionReport(name=name, total=len(cases))
    for case in cases:
        try:
            case.check()
        except NotImplementedError as error:
            report.pending.append((case.title, str(error)))
        except Exception as error:
            report.failures.append((case.title, f"{type(error).__name__}: {error}"))
        else:
            report.passed += 1
    return report


def check_value(function, args, expected, kwargs=None, output_kind=None):
    result = unchanged(function, *args, **(kwargs or {}))
    if output_kind == "list":
        assert isinstance(result, list), "Результат должен быть обычным списком"
    elif output_kind == "array":
        assert isinstance(result, np.ndarray), "Результат должен быть ndarray"
    elif output_kind == "integer":
        assert isinstance(result, (int, np.integer)) and not isinstance(result, bool), (
            "Ранг должен быть целым числом"
        )
    else:
        assert np.isscalar(result) and not isinstance(result, (bool, np.bool_)), (
            "Нужно вернуть одно число"
        )
    actual_shape, expected_shape = np.shape(result), np.shape(expected)
    assert actual_shape == expected_shape, (
        f"Форма результата {actual_shape}, ожидается {expected_shape}"
    )
    close(result, expected)


def value_case(title, function, args, expected, **kwargs):
    return Case(title, partial(check_value, function, args, expected, **kwargs))


def error_case(title, function, args, **kwargs):
    return Case(title, partial(raises, ValueError, unchanged, function, *args, **kwargs))


def vector_checks():
    groups = []
    vectors = ([3.0, -4.0], [-2.0, 0.0, 5.0], [0.0, 0.0], [-1.5], [-2.0, -7.0, -1.0])
    pairs = [
        ([1.0, 2.0, 3.0], [-2.0, 0.0, 4.0]),
        ([1.0, 1.0], [1.0, -1.0]),
        ([-1.0, 2.0], [2.0, -4.0]),
        ([0.0, 0.0], [3.0, 4.0]),
        ([1.5], [-2.0]),
    ]
    for label, backend in (("manual", manual), ("numpy_impl", numpy_impl)):
        groups.append(
            (
                f"{label}.dot",
                [
                    value_case(
                        f"a={a}, b={b}; ожидается {float(np.dot(a, b))}",
                        backend.dot,
                        (a, b),
                        float(np.dot(a, b)),
                    )
                    for a, b in pairs
                ],
            )
        )
        for name, order in (("norm_l1", 1), ("norm_l2", 2), ("norm_linf", np.inf)):
            groups.append(
                (
                    f"{label}.{name}",
                    [
                        value_case(
                            f"x={x}; ожидается {float(np.linalg.norm(x, ord=order))}",
                            getattr(backend, name),
                            (x,),
                            float(np.linalg.norm(x, ord=order)),
                        )
                        for x in vectors
                    ],
                )
            )
        for name in ("cosine_similarity", "cosine_distance"):
            function = getattr(backend, name)
            is_distance = name == "cosine_distance"
            cases = []
            for title, a, b, cosine in (
                ("совпадают направления", [3.0, 4.0], [6.0, 8.0], 1.0),
                ("перпендикулярны", [1.0, 1.0], [1.0, -1.0], 0.0),
                ("противоположны", [-1.0, 2.0], [2.0, -4.0], -1.0),
                ("угол 45 градусов", [1.0, 0.0], [1.0, 1.0], 2**-0.5),
            ):
                expected = 1 - cosine if is_distance else cosine
                cases.append(
                    value_case(
                        f"{title}: a={a}, b={b}; ожидается {expected}", function, (a, b), expected
                    )
                )
            for bad in ([0.0, 0.0], [1e-14, 0.0]):
                cases.append(error_case(f"a={bad}: нужен ValueError", function, (bad, [1.0, 0.0])))
                cases.append(error_case(f"b={bad}: нужен ValueError", function, ([1.0, 0.0], bad)))
            expected = 0.0 if is_distance else 1.0
            cases.append(
                value_case(
                    "eps=1e-16: вектор [1e-14, 0] допустим; учитывай переданный eps",
                    function,
                    ([1e-14, 0.0], [1.0, 0.0]),
                    expected,
                    kwargs={"eps": 1e-16},
                )
            )
            cases.append(
                error_case(
                    "eps=2: векторы длины 1 нужно отклонить; учитывай переданный eps",
                    function,
                    ([1.0, 0.0], [1.0, 0.0]),
                    eps=2.0,
                )
            )
            groups.append((f"{label}.{name}", cases))
    return groups


def matrix_checks():
    groups = []
    rng = np.random.default_rng(42)
    data = [
        (rng.normal(size=(m, k)), rng.normal(size=(k, n)), rng.normal(size=k))
        for m, k, n in ((2, 3, 4), (1, 4, 1), (4, 1, 3))
    ]
    for label, backend in (("manual", manual), ("numpy_impl", numpy_impl)):
        kind = "list" if backend is manual else "array"
        for name in ("matmul", "matvec", "transpose", "apply_linear_map"):
            function = getattr(backend, name)
            cases = []
            for a, b, vector in data:
                if name == "matmul":
                    args, expected = (a.tolist(), b.tolist()), a @ b
                elif name == "transpose":
                    args, expected = (a.tolist(),), a.T
                else:
                    args, expected = (a.tolist(), vector.tolist()), a @ vector
                cases.append(
                    value_case(
                        f"формы входов: {[np.shape(arg) for arg in args]}",
                        function,
                        args,
                        expected,
                        output_kind=kind,
                    )
                )
            if name == "apply_linear_map":
                cases.append(
                    Case(
                        "линейность: сумма и умножение на число", partial(check_linearity, function)
                    )
                )
            groups.append((f"{label}.{name}", cases))
        rank_name = "rank_by_row_reduction" if backend is manual else "rank"
        rank_cases = []
        for matrix in (
            [[0.0, 0.0], [0.0, 0.0]],
            [[0.0, 1.0], [1.0, 0.0]],
            [[1.0, 2.0], [2.0, 4.0], [3.0, 6.0]],
            [[1.0, 0.0, 1.0], [0.0, 1.0, 1.0]],
            [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
        ):
            expected = int(np.linalg.matrix_rank(matrix, tol=1e-10))
            rank_cases.append(
                value_case(
                    f"матрица {matrix}; ожидается ранг {expected}",
                    getattr(backend, rank_name),
                    (matrix,),
                    expected,
                    kwargs={"tol": 1e-10},
                    output_kind="integer",
                )
            )
        groups.append((f"{label}.{rank_name}", rank_cases))
    return groups


def check_linearity(function):
    matrix = [[1.0, 2.0], [-3.0, 1.0]]
    x, y, c = [1.0, 2.0], [-2.0, 4.0], -2.0
    left = unchanged(function, matrix, [x[i] + y[i] for i in range(2)])
    right = np.asarray(unchanged(function, matrix, x)) + unchanged(function, matrix, y)
    close(left, right)
    close(
        unchanged(function, matrix, [c * value for value in x]),
        c * np.asarray(unchanged(function, matrix, x)),
    )


def check_top_k_result(query, ids, vectors, k, expected_ids, expected_scores):
    result = unchanged(search.top_k, query, ids, vectors, k)
    assert isinstance(result, list) and len(result) == k, f"Нужен список из {k} соседей"
    actual_ids = [item["id"] for item in result]
    assert actual_ids == expected_ids, f"ID: получено {actual_ids}, ожидается {expected_ids}"
    assert all(type(item["score"]) is float for item in result), "score должен быть float"
    close([item["score"] for item in result], expected_scores)


def search_checks():
    ids = ["z", "b", "a", "left"]
    vectors = [[1.0, 0.0], [2.0, 0.0], [1.0, 1.0], [-1.0, 0.0]]
    cases = [
        Case(
            "top-3 и равные оценки: id по алфавиту",
            partial(
                check_top_k_result, [1.0, 0.0], ids, vectors, 3, ["b", "z", "a"], [1, 1, 2**-0.5]
            ),
        ),
        Case(
            "все оценки отрицательные",
            partial(
                check_top_k_result,
                [1.0, 0.0],
                ["a", "b"],
                [[-1.0, 0.0], [-1.0, 1.0]],
                1,
                ["b"],
                [-(2**-0.5)],
            ),
        ),
        error_case("нулевой запрос: ValueError", search.top_k, ([0.0, 0.0], ids, vectors, 1)),
        error_case(
            "короткий вектор коллекции: ValueError",
            search.top_k,
            ([1.0, 0.0], ["bad"], [[1e-14, 0.0]], 1),
        ),
    ]
    return [("search.top_k", cases), ("POST /similar", api_cases())]


def api_cases():
    cases = [
        Case(
            "корректный запрос: статус 200 и top-3",
            partial(check_api_payload, {"vector": [1, 0, 0], "k": 3}, 200),
        )
    ]
    for payload in (
        {},
        {"vector": []},
        {"vector": [1, 0]},
        {"vector": [0, 0, 0]},
        {"vector": [1e-14, 0, 0]},
        {"vector": [1, 0, 0], "k": 0},
        {"vector": [1, 0, 0], "k": 7},
    ):
        cases.append(
            Case(f"запрос {payload}: статус 422", partial(check_api_payload, payload, 422))
        )
    return cases


def check_api_payload(payload, expected_status):
    keys = ("E03_COLLECTION_PATH", "E03_EPS")
    previous = {key: os.environ.get(key) for key in keys}
    os.environ["E03_COLLECTION_PATH"] = str(ROOT / "exercises/engineering/e03/vectors.json")
    os.environ["E03_EPS"] = "1e-12"
    try:
        with TestClient(e03_service.app) as client:
            response = client.post("/similar", json=payload)
            assert response.status_code == expected_status, (
                f"Статус {response.status_code}, ожидается {expected_status}: {response.text}"
            )
            if expected_status == 200:
                result = response.json()["results"]
                assert [row["id"] for row in result] == ["right", "right_far", "diagonal"]
                close([row["score"] for row in result], [1, 1, 2**-0.5])
            else:
                assert "detail" in response.json(), "В ошибке должно быть поле detail"
    finally:
        for key, value in previous.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def checks_for_stage(number):
    if number == 1:
        return vector_checks()
    if number == 2:
        return matrix_checks()
    if number == 4:
        return search_checks()
    titles = {
        3: "Артефакты анализа и выводы",
        5: "Запущенный Docker-сервис",
        6: "Размеры, история образов и повторная проверка сервиса",
    }
    check = {3: stage_3, 5: stage_5, 6: stage_6}[number]
    return [(titles[number], [Case(titles[number], check)])]
