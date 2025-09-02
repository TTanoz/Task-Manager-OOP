from manager import TaskManager

def test_add_user_and_list(fresh_manager: TaskManager):
    tm = fresh_manager
    u = tm.add_user("Ali", "member")
    assert u is not None
    users = tm.list_users()
    assert len(users) == 1 and users[0].name == "Ali"

def test_add_project_and_list(fresh_manager: TaskManager):
    tm = fresh_manager
    p = tm.add_project("Website", "Revamp")
    assert p is not None
    projects = tm.list_projects()
    assert len(projects) == 1 and projects[0].name == "Website"

def test_add_task_minimal(fresh_manager: TaskManager):
    tm = fresh_manager
    p = tm.add_project("Site", "")
    t = tm.add_task("Login bug", project_id=p.id)
    assert t is not None
    assert t.status == "todo"
    assert t.id == 1

def test_add_task_invalid_refs(fresh_manager: TaskManager):
    tm = fresh_manager
    t1 = tm.add_task("No such project", project_id=999)
    assert t1 is None
    t2 = tm.add_task("No such user", assignee_id=777)
    assert t2 is None

def test_update_task_fields(fresh_manager: TaskManager):
    tm = fresh_manager
    t = tm.add_task("Title", "Desc", priority="low")
    ok = tm.update_task(t.id, {"title": "New", "priority": "high", "tags": ["bug", "auth"]})
    assert ok is True
    assert (t.title, t.priority, t.tags) == ("New", "high", ["bug", "auth"])

def test_change_task_status_flow(fresh_manager: TaskManager):
    tm = fresh_manager
    t = tm.add_task("Flow")
    assert tm.change_task_status(t.id, "in-progress")
    assert t.status == "in-progress"
    assert tm.change_task_status(t.id, "done")
    assert t.status == "done"

def test_assign_task(fresh_manager: TaskManager):
    tm = fresh_manager
    u = tm.add_user("Ali", "member")
    t = tm.add_task("Assign me")
    assert tm.assign_task(t.id, u.id) is True
    assert t.assignee_id == u.id

def test_delete_task(fresh_manager: TaskManager):
    tm = fresh_manager
    t = tm.add_task("Temp")
    assert tm.delete_task(t.id) is True
    assert len(tm.tasks) == 0

def test_delete_project_without_removing_tasks(fresh_manager: TaskManager):
    tm = fresh_manager
    p = tm.add_project("Proj", "")
    t = tm.add_task("Task", project_id=p.id)
    ok = tm.delete_project(p.id, remove_tasks=False)
    assert ok is True
    assert t.project_id is None

def test_delete_project_with_removing_tasks(fresh_manager: TaskManager):
    tm = fresh_manager
    p = tm.add_project("Proj2", "")
    t1 = tm.add_task("A", project_id=p.id)
    t2 = tm.add_task("B", project_id=p.id)
    ok = tm.delete_project(p.id, remove_tasks=True)
    assert ok is True
    remaining_ids = {x.id for x in tm.tasks}
    assert t1.id not in remaining_ids and t2.id not in remaining_ids
