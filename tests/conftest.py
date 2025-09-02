import json
import pytest
from pathlib import Path

from manager import TaskManager
import main


DEFAULT_DATA = {
    "projects": [],
    "tasks": [],
    "users": [],
    "next_ids": {"project": 1, "task": 1, "user": 1},
}


@pytest.fixture
def tmp_data_path(tmp_path: Path) -> Path:
    """
    Create a temp data/data.json path for each test.
    Initializes with an empty valid JSON structure.
    """
    data_dir = tmp_path / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    path = data_dir / "data.json"
    path.write_text(json.dumps(DEFAULT_DATA, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


@pytest.fixture
def fresh_manager(tmp_data_path: Path) -> TaskManager:
    """
    Returns a TaskManager instance that reads/writes to a temp JSON file (real I/O).
    Good for integration-like tests of load/save + CRUD.
    """
    tm = TaskManager(tmp_data_path)
    tm.load()
    return tm


@pytest.fixture
def patch_main_data_path(monkeypatch, tmp_data_path: Path) -> Path:
    """
    Patches main.DATA_PATH so CLI code under main.py uses the temp JSON file.
    Use this when importing/calling functions from main in tests.
    """
    monkeypatch.setattr(main, "DATA_PATH", tmp_data_path)
    return tmp_data_path


@pytest.fixture
def capture_output(capsys):
    """
    Helper to run a function and capture its stdout/stderr.
    Usage:
        out = capture_output(lambda: print("hello"))
        assert "hello" in out.out
    """
    def _run(func, *args, **kwargs):
        func(*args, **kwargs)
        return capsys.readouterr()
    return _run


@pytest.fixture
def make_input(monkeypatch):
    """
    Provides sequential answers for input() calls.
    Example:
        make_input(["Ali", "member"])
        name = input("Enter user name: ")
        role = input("Enter role: ")
    """
    def _factory(answers):
        it = iter(answers)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(it))
    return _factory