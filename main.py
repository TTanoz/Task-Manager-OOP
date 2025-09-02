from pathlib import Path
from manager import TaskManager
from utils import safe_int_input, safe_date_input, parse_csv

DATA_PATH = Path("data/data.json")

def main():
    manager = TaskManager(DATA_PATH)
    manager.load()

    while True:
        print("\n==== Task Manager ====")
        print("1. Add User")
        print("2. Add Project")
        print("3. Add Task")
        print("4. List Users")
        print("5. List Projects")
        print("6. List Tasks")
        print("7. Update Task")
        print("8. Change Task Status")
        print("9. Assign Task to User")
        print("10. Delete Task")
        print("11. Save & Exit")

        choice = safe_int_input("Enter your choice: ")

        # ---------------- Users ----------------
        if choice == 1:
            name = input("Enter user name: ").strip()
            role = input("Enter role (member/manager): ").strip()
            user = manager.add_user(name, role)
            if user:
                print(f"✅ User added: {user.name}")
            else:
                print("❌ Failed to add user.")

        # ---------------- Projects ----------------
        elif choice == 2:
            name = input("Enter project name: ").strip()
            desc = input("Enter description: ").strip()
            project = manager.add_project(name, desc)
            if project:
                print(f"✅ Project added: {project.name}")
            else:
                print("❌ Failed to add project.")

        # ---------------- Tasks ----------------
        elif choice == 3:
            title = input("Enter task title: ").strip()
            desc = input("Enter description: ").strip()
            priority = input("Enter priority (low/medium/high): ").strip()
            due = safe_date_input("Enter due date (YYYY-MM-DD) or press Enter to skip: ")
            project_id = safe_int_input("Enter project ID (0 to skip): ")
            if project_id == 0:
                project_id = None
            assignee_id = safe_int_input("Enter assignee user ID (0 to skip): ")
            if assignee_id == 0:
                assignee_id = None
            tags = parse_csv(input("Enter tags (comma-separated): "))
            task = manager.add_task(
                title=title,
                description=desc,
                priority=priority,
                due_date=due,
                project_id=project_id,
                assignee_id=assignee_id,
                tags=tags
            )
            if task:
                print(f"✅ Task added: {task.title}")
            else:
                print("❌ Failed to add task.")

        elif choice == 4:
            users = manager.list_users()
            if users:
                for u in users:
                    print(f"[{u.id}] {u.name} - {u.role}")
            else:
                print("No users found.")

        elif choice == 5:
            projects = manager.list_projects()
            if projects:
                for p in projects:
                    print(f"[{p.id}] {p.name} - {p.description}")
            else:
                print("No projects found.")

        elif choice == 6:
            tasks = manager.list_tasks()
            if tasks:
                for t in tasks:
                    print(f"[{t.id}] {t.title} | Status: {t.status} | Priority: {t.priority}")
            else:
                print("No tasks found.")

        elif choice == 7:
            tid = safe_int_input("Enter task ID to update: ")
            fields = {}
            new_title = input("New title (leave blank to keep current): ").strip()
            if new_title:
                fields["title"] = new_title
            new_desc = input("New description (leave blank to keep current): ").strip()
            if new_desc:
                fields["description"] = new_desc
            new_priority = input("New priority (low/medium/high) (leave blank to keep current): ").strip()
            if new_priority:
                fields["priority"] = new_priority
            due = safe_date_input("New due date (YYYY-MM-DD) or press Enter to skip: ")
            if due:
                fields["due_date"] = due
            ok = manager.update_task(tid, fields)
            print("✅ Task updated." if ok else "❌ Update failed.")

        elif choice == 8:
            tid = safe_int_input("Enter task ID: ")
            new_status = input("Enter new status (todo/in-progress/done): ").strip()
            ok = manager.change_task_status(tid, new_status)
            print("✅ Status updated." if ok else "❌ Failed to update status.")

        elif choice == 9:
            tid = safe_int_input("Enter task ID: ")
            uid = safe_int_input("Enter user ID to assign: ")
            ok = manager.assign_task(tid, uid)
            print("✅ Task assigned." if ok else "❌ Assignment failed.")

        elif choice == 10:
            tid = safe_int_input("Enter task ID to delete: ")
            ok = manager.delete_task(tid)
            print("✅ Task deleted." if ok else "❌ Task not found.")

        elif choice == 11:
            print("Saving data and exiting...")
            manager.save()
            break

        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
