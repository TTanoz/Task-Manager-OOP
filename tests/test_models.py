from models import Task, User, Project, task_from_dict, project_from_dict, user_from_dict
import pytest
from datetime import date, timedelta


def test_creation_defaults():
    t = Task(id = 1, title = "Login", description= "bug")
    assert t.status == "todo"
    assert t.priority == "medium"
    assert t.due_date == None

def test_task_invalid_status_raises():
    with pytest.raises(ValueError) as exc:
        Task(id=1, title="Login", description="bug", status="weird")
    assert "Invalid status" in str(exc.value)

def test_task_invalid_priority_raises():
    with pytest.raises(ValueError) as exc:
        Task(id=1, title="Login", description="bug", priority="P4")
    assert "Invalid priority" in str(exc.value)

def test_task_invalid_date_raises():
    with pytest.raises(ValueError) as exc:
        Task(id=1, title="Login", description="bug", due_date="2025/12/31")
    assert "Invalid date" in str(exc.value)

def test_task_matches_title_desc_tags():
    t = Task(id=1, title="API Error", description="Timeout", tags=["Backend", "Auth"])
    assert t.matches("api") is True
    assert t.matches("timeout") is True
    assert t.matches("auth") is True
    assert t.matches("frontend") is False

def test_task_is_overdue():
    due = (date.today() - timedelta(days=1)).strftime("%Y-%m-%d")
    t = Task(
        id=1,
        title="Fix Bug",
        description="Login page bug",
        due_date=due
    )
    assert t.is_overdue() is True

def test_user_from_to_dict_roundtrip():
    u1 = User(1, "Osimhen", "member")
    d = u1.to_dict()
    u2 = user_from_dict(d)
    assert u2.id == 1 and u2.name == "Osimhen" and u2.role == "member"

def test_project_from_to_dict_roundtrip():
    p1 = Project(1, "Gala", "Five Stars")
    d = p1.to_dict()
    p2 = project_from_dict(d)
    assert p2.id == 1 and p2.name == "Gala" and p2.description == "Five Stars"