DATE_TYPE = "%Y-%m-%d"

from datetime import datetime, date
from typing import Optional

DATE_FMT = "%Y-%m-%d"

class Task:
    def __init__(
        self,
        id: int,
        title: str,
        description: str = "",
        status: str = "todo",          # "todo" | "in-progress" | "done"
        priority: str = "medium",      # "low" | "medium" | "high"
        due_date: Optional[str] = None,  # "YYYY-MM-DD" | None
        project_id: Optional[int] = None,
        assignee_id: Optional[int] = None,
        tags: Optional[list[str]] = None,
    ):
        # normalize primitives
        self.id = id
        self.title = (title or "").strip()
        self.description = (description or "").strip()

        # validate + normalize status/priority
        self.status = self._normalize_status(status)
        self.priority = self._normalize_priority(priority)

        # validate date (or None), keep as string for JSON
        self.due_date = self._parse_date_or_none(due_date)

        # other fields
        self.project_id = project_id
        self.assignee_id = assignee_id
        self.tags = [str(t).strip() for t in (tags or []) if str(t).strip()]

    # ---------- validators / normalizers ----------
    def _normalize_status(self, value: str) -> str:
        v = (value or "").strip().lower()
        if not self._validate_status(v):
            raise ValueError(f"Invalid status: {value!r}. Options: {{'todo','in-progress','done'}}")
        return v

    def _normalize_priority(self, value: str) -> str:
        v = (value or "").strip().lower()
        if not self._validate_priority(v):
            raise ValueError(f"Invalid priority: {value!r}. Options: {{'low','medium','high'}}")
        return v

    def _validate_status(self, v: str) -> bool:
        return v in {"todo", "in-progress", "done"}

    def _validate_priority(self, v: str) -> bool:
        return v in {"low", "medium", "high"}

    def _parse_date_or_none(self, s: Optional[str]) -> Optional[str]:
        if s is None or str(s).strip() == "":
            return None
        try:
            # validate format; keep original string for JSON
            datetime.strptime(str(s).strip(), DATE_FMT)
            return str(s).strip()
        except ValueError:
            raise ValueError(f"Invalid date: {s!r}. Expected format: {DATE_FMT}")

    # ---------- behavior ----------
    def mark_in_progress(self) -> None:
        self.status = "in-progress"

    def mark_done(self) -> None:
        self.status = "done"

    def is_overdue(self) -> bool:
        if not self.due_date:
            return False
        today = date.today()
        due = datetime.strptime(self.due_date, DATE_FMT).date()
        return today > due

    def matches(self, query: str) -> bool:
        q = (query or "").strip().lower()
        if not q:
            return False
        title = self.title.lower()
        desc = self.description.lower()
        tags_l = [t.lower() for t in self.tags]
        return q in title or q in desc or q in tags_l

    # ---------- serialization ----------
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "due_date": self.due_date,
            "project_id": self.project_id,
            "assignee_id": self.assignee_id,
            "tags": self.tags,
        }

def task_from_dict(data: dict) -> Task:
    return Task(
        id=data["id"],
        title=data.get("title", ""),
        description=data.get("description", ""),
        status=data.get("status", "todo"),
        priority=data.get("priority", "medium"),
        due_date=data.get("due_date"),
        project_id=data.get("project_id"),
        assignee_id=data.get("assignee_id"),
        tags=data.get("tags", []),
    )


class User:
    def __init__(self, id: int, name: str, role: str):
        allowed_roles = ["member", "manager"]
        # Normalize and validate role
        self.role = role.strip().lower()
        if self.role not in allowed_roles:
            raise ValueError(f"Invalid Role: {self.role}. Options: {allowed_roles}")
        # Normalize name
        self.id = id
        self.name = name.strip()
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "role": self.role
        }

def user_from_dict(d: dict) -> User:
    return User(
        id=d["id"],
        name=d.get("name", "").strip(),
        role=d.get("role", "member").strip().lower(),
    )

class Project:
    def __init__(self, id: int, name: str, description: str):
        self.id = id
        self.name = name.strip()
        self.description = description.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description
        }

def project_from_dict(d: dict) -> Project:
    return Project(
        id=d["id"],
        name=d.get("name", "").strip(),
        description=d.get("description", "").strip(),
    )



