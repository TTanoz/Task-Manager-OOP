from datetime import date, timedelta
from manager import TaskManager

DATE_FMT = "%Y-%m-%d"

def test_list_tasks_filters_status_priority_q(fresh_manager: TaskManager):
    tm = fresh_manager
    p = tm.add_project("Site", "")
    u = tm.add_user("Ali", "member")
    t1 = tm.add_task("API bug", "Timeout", priority="high", project_id=p.id, assignee_id=u.id, tags=["backend"])
    t2 = tm.add_task("UI polish", "Border radius", priority="low", project_id=p.id, tags=["ui"])

    res1 = tm.list_tasks({"status": "todo"})
    assert t1 in res1 and t2 in res1

    res2 = tm.list_tasks({"priority": "high"})
    assert t1 in res2 and t2 not in res2

    res3 = tm.list_tasks({"q": "backend"})
    assert t1 in res3 and t2 not in res3

def test_list_tasks_filters_due_before_after(fresh_manager: TaskManager):
    tm = fresh_manager
    today = date.today()
    due_soon = (today + timedelta(days=2)).strftime(DATE_FMT)
    due_late = (today + timedelta(days=10)).strftime(DATE_FMT)
    t_soon = tm.add_task("Soon", due_date=due_soon)
    t_late = tm.add_task("Late", due_date=due_late)

    res_before = tm.list_tasks({"due_before": (today + timedelta(days=5)).strftime(DATE_FMT)})
    assert t_soon in res_before and t_late not in res_before

    res_after = tm.list_tasks({"due_after": (today + timedelta(days=5)).strftime(DATE_FMT)})
    assert t_late in res_after and t_soon not in res_after

def test_tasks_by_project_and_user(fresh_manager: TaskManager):
    tm = fresh_manager
    p = tm.add_project("Mobile", "")
    u = tm.add_user("Veli", "member")
    t1 = tm.add_task("X", project_id=p.id, assignee_id=u.id)
    t2 = tm.add_task("Y", project_id=p.id)
    assert tm.tasks_by_project(p.id) == [t1, t2]
    assert tm.tasks_by_user(u.id) == [t1]

def test_project_progress(fresh_manager: TaskManager):
    tm = fresh_manager
    p = tm.add_project("Progress", "")
    a = tm.add_task("A", project_id=p.id)
    b = tm.add_task("B", project_id=p.id)
    tm.change_task_status(b.id, "done")
    assert tm.project_progress(p.id) == 50.0

def test_user_workload(fresh_manager: TaskManager):
    tm = fresh_manager
    u = tm.add_user("Ali", "member")
    a = tm.add_task("A", assignee_id=u.id)              # todo
    b = tm.add_task("B", assignee_id=u.id)              # todo -> in-progress
    tm.change_task_status(b.id, "in-progress")
    c = tm.add_task("C", assignee_id=u.id)              # todo -> done
    tm.change_task_status(c.id, "done")
    wl = tm.user_workload(u.id)
    assert wl == {"total": 3, "todo": 1, "in-progress": 1, "done": 1}

def test_upcoming_tasks(fresh_manager: TaskManager):
    tm = fresh_manager
    today = date.today()
    t1 = tm.add_task("S1", due_date=(today + timedelta(days=3)).strftime(DATE_FMT))
    t2 = tm.add_task("S2", due_date=(today + timedelta(days=8)).strftime(DATE_FMT))
    t3 = tm.add_task("Done", due_date=(today + timedelta(days=2)).strftime(DATE_FMT))
    tm.change_task_status(t3.id, "done")
    res = tm.upcoming_tasks(days=7)
    assert t1 in res and t2 not in res and t3 not in res
