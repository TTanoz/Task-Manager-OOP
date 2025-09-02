import json
import main


def test_cli_add_user_and_exit(patch_main_data_path, make_input):
    make_input(["1", "Ali", "member", "11"])
    main.main()

    data = json.loads(patch_main_data_path.read_text(encoding="utf-8"))
    users = data.get("users", [])
    assert any(u.get("name") == "Ali" and u.get("role") == "member" for u in users)


def test_cli_add_project_add_task_and_exit(patch_main_data_path, make_input):
    make_input([
        "2", "Website", "Revamp UI/UX",
        "3", "Login bug", "Fail on submit", "high", "",
        "0",
        "0",
        "backend, auth",
        "11"
    ])
    main.main()

    data = json.loads(patch_main_data_path.read_text(encoding="utf-8"))
    projects = data.get("projects", [])
    tasks = data.get("tasks", [])

    assert any(p.get("name") == "Website" for p in projects)
    assert any(t.get("title") == "Login bug" and t.get("priority") == "high" for t in tasks)