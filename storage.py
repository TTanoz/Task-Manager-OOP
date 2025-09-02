import json
from pathlib import Path

DEFAULT_DATA = {
    "projects": [],
    "tasks": [],
    "users": [],
    "next_ids": {"project": 1, "task": 1, "user": 1}
}

def load_data(path: Path) -> dict:
    if not path.exists():
        return DEFAULT_DATA.copy()

    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return DEFAULT_DATA.copy()

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return DEFAULT_DATA.copy()

    if not isinstance(data, dict):
        return DEFAULT_DATA.copy()

    if not all(key in data for key in ("projects", "tasks", "users", "next_ids")):
        return DEFAULT_DATA.copy()

    projects = data.get("projects")
    tasks = data.get("tasks")
    users = data.get("users")
    next_ids = data.get("next_ids")

    if not isinstance(projects, list) or not isinstance(tasks, list) \
       or not isinstance(users, list) or not isinstance(next_ids, dict):
        return DEFAULT_DATA.copy()

    return {
        "projects": projects,
        "tasks": tasks,
        "users": users,
        "next_ids": next_ids
    }

def save_data(path: Path, projects, tasks, users, next_ids):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "projects": [p.to_dict() for p in projects],
        "tasks": [t.to_dict() for t in tasks],
        "users": [u.to_dict() for u in users],
        "next_ids": next_ids
    }
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

