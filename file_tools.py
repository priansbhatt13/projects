"""Basic text-file operations."""
from pathlib import Path


def _safe_path(filename):
    path = Path(filename)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError("Use a file name in the current project folder.")
    return path


def create_file(filename):
    path = _safe_path(filename)
    path.touch(exist_ok=True)
    return path


def write_file(filename, content):
    path = _safe_path(filename)
    path.write_text(content, encoding="utf-8")
    return path


def read_file(filename):
    path = _safe_path(filename)
    return path.read_text(encoding="utf-8")


def append_file(filename, content):
    path = _safe_path(filename)
    with path.open("a", encoding="utf-8") as file:
        file.write(content)
    return path
