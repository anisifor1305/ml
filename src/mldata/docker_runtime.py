"""Обнаружение Docker CLI, в том числе штатной пользовательской установки на Mac."""

import os
import shutil
from pathlib import Path


def find_docker():
    candidates = [
        shutil.which("docker"),
        str(Path.home() / ".docker" / "bin" / "docker"),
        "/Applications/Docker.app/Contents/Resources/bin/docker",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file() and os.access(candidate, os.X_OK):
            return candidate
    return None
