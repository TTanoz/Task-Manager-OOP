from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime, date, timedelta

from models import Task, User, Project
from models import task_from_dict, user_from_dict, project_from_dict

DATE_FMT = "%Y-%m-%d"

DEFAULT_DATA = {
    "projects": [],
    "tasks": [],
    "users": [],
    "next_ids": {"project": 1, "task": 1, "user": 1},
}


class TaskManager:
    def __init__(self, data_path: str | Path = "data/data.json"):
        self.data_path = Path(data_path)
        self.projects: List[Project] = []
        self.tasks: List[Task] = []
        self.users: List[User] = []
        self.next_ids: Dict[str, int] = {"project": 1, "task": 1, "user": 1}

    # -------------------- Persistence --------------------
    def load(self) -> None:
        """
        If file is missing/empty/invalid, apply defaults.
        Otherwise parse JSON -> objects and restore next_ids (or recompute).
        """
        if not self.data_path.exists():
            self._apply_default()
            return

        text = self.data_path.read_text(encoding="utf-8").strip()
        if not text:
            self._apply_default()
            return

        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            self._apply_default()
            return

        projects_raw = data.get("projects", [])
        tasks_raw = data.get("tasks", [])
        users_raw = data.get("users", [])

        self.projects = [project_from_dict(p) for p in projects_raw]
        self.tasks = [task_from_dict(t) for t in tasks_raw]
        self.users = [user_from_dict(u) for u in users_raw]

        nx = data.get("next_ids")
        if not isinstance(nx, dict) or not all(k in nx for k in ("project", "task", "user")):
            self._recompute_next_ids()
        else:
            try:
                self.next_ids = {
                    "project": int(nx.get("project", 1)),
                    "task": int(nx.get("task", 1)),
                    "user": int(nx.get("user", 1)),
                }
            except (TypeError, ValueError):
                self._recompute_next_ids()

    def save(self) -> None:
        """Serialize objects with .to_dict() and write pretty JSON."""
        self.data_path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "projects": [p.to_dict() for p in self.projects],
            "tasks": [t.to_dict() for t in self.tasks],
            "users": [u.to_dict() for u in self.users],
            "next_ids": self.next_ids,
        }
        self.data_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    # -------------------- Helpers --------------------
    def _apply_default(self) -> None:
        self.projects = []
        self.tasks = []
        self.users = []
        self.next_ids = {"project": 1, "task": 1, "user": 1}

    def _recompute_next_ids(self) -> None:
        max_project = max((p.id for p in self.projects), default=0)
        max_task = max((t.id for t in self.tasks), default=0)
        max_user = max((u.id for u in self.users), default=0)
        self.next_ids = {
            "project": max_project + 1,
            "task": max_task + 1,
            "user": max_user + 1,
        }

    def _gen_id(self, kind: str) -> int:
        nid = self.next_ids[kind]
        self.next_ids[kind] = nid + 1
        return nid

    def _find_project(self, pid: int) -> Optional[Project]:
        for p in self.projects:
            if p.id == pid:
                return p
        return None

    def _find_task(self, tid: int) -> Optional[Task]:
        for t in self.tasks:
            if t.id == tid:
                return t
        return None

    def _find_user(self, uid: int) -> Optional[User]:
        for u in self.users:
            if u.id == uid:
                return u
        return None

    def _parse_date_or_none(self, s: Optional[str]) -> Optional[date]:
        if s is None or str(s).strip() == "":
            return None
        return datetime.strptime(str(s).strip(), DATE_FMT).date()

    # -------------------- Users --------------------
    def add_user(self, name: str, role: str = "member") -> Optional[User]:
        name = (name or "").strip()
        if not name:
            print("Name cannot be empty")
            return None
        uid = self._gen_id("user")
        u = User(uid, name, role)
        self.users.append(u)
        self.save()
        return u

    def list_users(self) -> List[User]:
        return self.users

    # -------------------- Projects --------------------
    def add_project(self, name: str, description: str = "") -> Optional[Project]:
        name = (name or "").strip()
        if not name:
            print("Project name cannot be empty")
            return None
        pid = self._gen_id("project")
        p = Project(pid, name, description or "")
        self.projects.append(p)
        self.save()
        return p

    def list_projects(self) -> List[Project]:
        return self.projects

    def delete_project(self, project_id: int, remove_tasks: bool = False) -> bool:
        idx = -1
        for i, p in enumerate(self.projects):
            if p.id == project_id:
                idx = i
                break
        if idx == -1:
            return False

        if remove_tasks:
            self.tasks = [t for t in self.tasks if t.project_id != project_id]
        else:
            for t in self.tasks:
                if t.project_id == project_id:
                    t.project_id = None
        del self.projects[idx]

        self.save()
        return True

    # -------------------- Tasks (CRUD) --------------------
    def add_task(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",
        due_date: Optional[str] = None,
        project_id: Optional[int] = None,
        assignee_id: Optional[int] = None,
        tags: Optional[List[str]] = None,
        status: str = "todo",
    ) -> Optional[Task]:
        title = (title or "").strip()
        if not title:
            print("Title cannot be empty")
            return None

        # Validate foreign keys if provided
        if project_id is not None and self._find_project(project_id) is None:
            print(f"Invalid project_id: {project_id}")
            return None
        if assignee_id is not None and self._find_user(assignee_id) is None:
            print(f"Invalid assignee_id: {assignee_id}")
            return None

        tid = self._gen_id("task")
        t = Task(
            id=tid,
            title=title,
            description=description or "",
            status=status,
            priority=priority,
            due_date=due_date,
            project_id=project_id,
            assignee_id=assignee_id,
            tags=tags or [],
        )
        self.tasks.append(t)
        self.save()
        return t

    def update_task(self, task_id: int, fields: Dict[str, Any]) -> bool:
        """
        Updatable fields: title, description, status, priority, due_date,
                          project_id, assignee_id, tags
        """
        t = self._find_task(task_id)
        if not t:
            return False

        # Title/Desc
        if "title" in fields and fields["title"] is not None:
            new_title = str(fields["title"]).strip()
            if not new_title:
                print("Title cannot be empty")
                return False
            t.title = new_title

        if "description" in fields and fields["description"] is not None:
            t.description = str(fields["description"]).strip()

        if "status" in fields and fields["status"] is not None:
            t.status = t._normalize_status(str(fields["status"]))
        if "priority" in fields and fields["priority"] is not None:
            t.priority = t._normalize_priority(str(fields["priority"]))

        # Due date
        if "due_date" in fields:
            dd = fields["due_date"]
            # None or string
            t.due_date = t._parse_date_or_none(dd)

        # FKs
        if "project_id" in fields:
            pid = fields["project_id"]
            if pid is not None and self._find_project(int(pid)) is None:
                print(f"Invalid project_id: {pid}")
                return False
            t.project_id = int(pid) if pid is not None else None

        if "assignee_id" in fields:
            uid = fields["assignee_id"]
            if uid is not None and self._find_user(int(uid)) is None:
                print(f"Invalid assignee_id: {uid}")
                return False
            t.assignee_id = int(uid) if uid is not None else None

        if "tags" in fields and fields["tags"] is not None:
            t.tags = [str(x).strip() for x in (fields["tags"] or []) if str(x).strip()]

        self.save()
        return True

    def change_task_status(self, task_id: int, new_status: str) -> bool:
        t = self._find_task(task_id)
        if not t:
            return False
        ns = t._normalize_status(new_status)
        if ns == "in-progress":
            t.mark_in_progress()
        elif ns == "done":
            t.mark_done()
        else:
            t.status = ns
        self.save()
        return True

    def delete_task(self, task_id: int) -> bool:
        for i, t in enumerate(self.tasks):
            if t.id == task_id:
                del self.tasks[i]
                self.save()
                return True
        return False

    def assign_task(self, task_id: int, user_id: int) -> bool:
        t = self._find_task(task_id)
        if not t:
            return False
        u = self._find_user(user_id)
        if not u:
            return False
        t.assignee_id = user_id
        self.save()
        return True

    # -------------------- Queries / Reports --------------------
    def list_tasks(self, filters: Optional[Dict[str, Any]] = None) -> List[Task]:
        """
        Filters (all optional):
            - status: "todo"|"in-progress"|"done"
            - priority: "low"|"medium"|"high"
            - project_id: int
            - assignee_id: int
            - q: substring in title/description/tags (case-insensitive)
            - due_before: "YYYY-MM-DD"
            - due_after: "YYYY-MM-DD"
        """
        filters = filters or {}
        status = filters.get("status")
        priority = filters.get("priority")
        project_id = filters.get("project_id")
        assignee_id = filters.get("assignee_id")
        q = filters.get("q")
        due_before = self._parse_date_or_none(filters.get("due_before"))
        due_after = self._parse_date_or_none(filters.get("due_after"))

        def _ok(t: Task) -> bool:
            if status and t.status != str(status).lower().strip():
                return False
            if priority and t.priority != str(priority).lower().strip():
                return False
            if project_id is not None and t.project_id != int(project_id):
                return False
            if assignee_id is not None and t.assignee_id != int(assignee_id):
                return False
            if q and not t.matches(str(q)):
                return False
            if due_before:
                t_due = self._parse_date_or_none(t.due_date)
                if not t_due or not (t_due < due_before):
                    return False
            if due_after:
                t_due = self._parse_date_or_none(t.due_date)
                if not t_due or not (t_due > due_after):
                    return False
            return True

        return [t for t in self.tasks if _ok(t)]

    def tasks_by_project(self, project_id: int) -> List[Task]:
        return [t for t in self.tasks if t.project_id == project_id]

    def tasks_by_user(self, user_id: int) -> List[Task]:
        return [t for t in self.tasks if t.assignee_id == user_id]

    def project_progress(self, project_id: int) -> Optional[float]:
        ts = self.tasks_by_project(project_id)
        if not ts:
            return 0.0
        done = sum(1 for t in ts if t.status == "done")
        return round((done / len(ts)) * 100.0, 2)

    def user_workload(self, user_id: int) -> Dict[str, int]:
        ts = self.tasks_by_user(user_id)
        return {
            "total": len(ts),
            "todo": sum(1 for t in ts if t.status == "todo"),
            "in-progress": sum(1 for t in ts if t.status == "in-progress"),
            "done": sum(1 for t in ts if t.status == "done"),
        }

    def upcoming_tasks(self, days: int = 7) -> List[Task]:
        """Tasks with due_date within next `days` and not done."""
        today = date.today()
        lim = today + timedelta(days=days)
        res: List[Task] = []
        for t in self.tasks:
            if t.status == "done":
                continue
            d = self._parse_date_or_none(t.due_date)
            if d and today <= d <= lim:
                res.append(t)
        return res
