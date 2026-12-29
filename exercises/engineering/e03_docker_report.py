"""Готовый сбор фактических размеров и истории двух Docker-образов E03."""

import json
import subprocess
from pathlib import Path

from mldata.docker_runtime import find_docker

OUTPUT = Path(__file__).resolve().parents[1] / "outputs" / "e03"


def inspect_image(name):
    docker = find_docker()
    if docker is None:
        raise RuntimeError("Docker CLI не найден")
    raw = subprocess.check_output([docker, "image", "inspect", name], text=True, timeout=30)
    info = json.loads(raw)[0]
    history = subprocess.check_output(
        [docker, "history", "--no-trunc", "--format", "{{json .}}", name], text=True, timeout=30
    )
    return {
        "name": name,
        "id": info["Id"],
        "bytes": info["Size"],
        "architecture": info["Architecture"],
        "history": [json.loads(line) for line in history.splitlines() if line.strip()],
    }


def main():
    if find_docker() is None:
        raise SystemExit("Docker не найден. Эта команда нужна только на этапе 6.")
    baseline = inspect_image("mldata-e03:baseline")
    optimized = inspect_image("mldata-e03:optimized")
    assert baseline["architecture"] == optimized["architecture"], "Сравнивай одну архитектуру"
    report = {
        "baseline": baseline,
        "optimized": optimized,
        "reduction_percent": 100 * (1 - optimized["bytes"] / baseline["bytes"]),
    }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT / "docker_report.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(f"До: {baseline['bytes']} байт; после: {optimized['bytes']} байт.")
    print(f"Сокращение: {report['reduction_percent']:.1f}%. Отчёт: {path}")


if __name__ == "__main__":
    main()
