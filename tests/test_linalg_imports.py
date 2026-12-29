"""Контейнер поиска не должен требовать табличные зависимости mldata."""

import subprocess
import sys
from pathlib import Path


def test_linalg_import_without_table_dependencies():
    script = """
import importlib.abc
import sys

class NoTableDependencies(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split('.')[0] in {'pandas', 'pyarrow'}:
            raise ImportError('Table dependency imported by vector service: ' + fullname)
        return None

sys.meta_path.insert(0, NoTableDependencies())
from exercises.engineering.e03_service import app
from mldata import ExperimentConfig
from mldata.config import ExperimentConfig as DirectConfig
assert ExperimentConfig is DirectConfig
assert app.title == 'E03: поиск по векторам'
"""
    subprocess.run(
        [sys.executable, "-c", script], cwd=Path(__file__).resolve().parents[1], check=True
    )
