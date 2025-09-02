import json
from pathlib import Path
from manager import TaskManager

def test_load_when_file_missing_returns_defaults(tmp_path: Path):
    path = tmp_path / "data.json"
    tm = TaskManager(path)
    tm.load()
    assert tm.next_ids == {"project": 1, "task": 1, "user": 1}
    assert tm.projects == [] and tm.tasks == [] and tm.users == []

def test_load_invalid_json_returns_defaults(tmp_path: Path):
    path = tmp_path / "data.json"
    path.write_text("{invalid json", encoding="utf-8")
    tm = TaskManager(path)
    tm.load()
    assert tm.projects == [] and tm.tasks == [] and tm.users == []

def test_save_and_load_roundtrip(tmp_path: Path):
    path = tmp_path / "data.json"
    tm = TaskManager(path)
    tm.load()
    u = tm.add_user("Ali", "member")
    p = tm.add_project("Proj", "Desc")
    t = tm.add_task("Task", project_id=p.id, assignee_id=u.id)
    tm2 = TaskManager(path)
    tm2.load()
    assert len(tm2.users) == 1 and tm2.users[0].name == "Ali"
    assert len(tm2.projects) == 1 and tm2.projects[0].name == "Proj"
    assert len(tm2.tasks) == 1 and tm2.tasks[0].title == "Task"
