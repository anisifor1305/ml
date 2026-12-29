"""Проверки учебного запуска: ошибки одной функции не скрывают остальные."""

import numpy as np
import pytest

from exercises.engineering.e03 import acceptance as checks


def test_cases_continue_after_failure_and_pending():
    visited = []

    def broken():
        visited.append("broken")
        raise ValueError("bad input")

    def pending():
        visited.append("pending")
        raise NotImplementedError("not written")

    def good():
        visited.append("good")

    report = checks.run_cases(
        "example",
        [
            checks.Case("wrong", broken),
            checks.Case("missing", pending),
            checks.Case("correct", good),
        ],
    )
    assert visited == ["broken", "pending", "good"]
    assert report.passed == 1
    assert len(report.failures) == 1
    assert len(report.pending) == 1
    assert report.total == 3
    assert not report.ok


def test_vector_functions_are_checked_independently(monkeypatch):
    def pending(x):
        raise NotImplementedError("norm not written")

    monkeypatch.setattr(checks.numpy_impl, "dot", np.dot)
    monkeypatch.setattr(checks.numpy_impl, "norm_l1", pending)
    selected = dict(checks.vector_checks())
    missing = checks.run_cases("numpy_impl.norm_l1", selected["numpy_impl.norm_l1"])
    working = checks.run_cases("numpy_impl.dot", selected["numpy_impl.dot"])
    assert missing.pending and not missing.ok
    assert working.ok


@pytest.mark.parametrize("name", ["cosine_similarity", "cosine_distance"])
def test_cosine_checks_detect_ignored_eps(monkeypatch, name):
    def ignores_eps(a, b, eps=1e-12):
        left, right = np.linalg.norm(a), np.linalg.norm(b)
        if left < 1e-12 or right < 1e-12:
            raise ValueError("small")
        value = np.dot(a, b) / (left * right)
        return 1 - value if name == "cosine_distance" else value

    monkeypatch.setattr(checks.numpy_impl, name, ignores_eps)
    key = "numpy_impl." + name
    report = checks.run_cases(key, dict(checks.vector_checks())[key])
    assert len(report.failures) == 2
    assert all("eps=" in title for title, message in report.failures)
    assert not report.ok


def test_input_mutation_is_detected_even_when_function_raises():
    def changes_then_fails(values):
        values[0] = 100
        raise ValueError("error after mutation")

    with pytest.raises(AssertionError, match="Изменился вход"):
        checks.unchanged(changes_then_fails, [1, 2])


def test_matrix_shape_cannot_pass_through_broadcasting():
    with pytest.raises(AssertionError, match="Форма результата"):
        checks.check_value(
            lambda: np.array([1.0, 2.0]),
            (),
            np.array([[1.0, 2.0], [1.0, 2.0]]),
            output_kind="array",
        )


def test_every_student_function_has_its_own_group():
    vector_names = {name for name, cases in checks.checks_for_stage(1)}
    matrix_names = {name for name, cases in checks.checks_for_stage(2)}
    expected_vectors = {
        prefix + "." + name
        for prefix in ("manual", "numpy_impl")
        for name in (
            "dot",
            "norm_l1",
            "norm_l2",
            "norm_linf",
            "cosine_similarity",
            "cosine_distance",
        )
    }
    expected_matrices = {
        prefix + "." + name
        for prefix in ("manual", "numpy_impl")
        for name in ("matmul", "matvec", "transpose", "apply_linear_map")
    }
    expected_matrices |= {"manual.rank_by_row_reduction", "numpy_impl.rank"}
    assert vector_names == expected_vectors
    assert matrix_names == expected_matrices
    assert {name for name, cases in checks.checks_for_stage(4)} == {"search.top_k", "POST /similar"}
