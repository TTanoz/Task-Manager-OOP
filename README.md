# Task Manager (Projects & Users)

A simple **Object-Oriented Python CLI application** to manage tasks, projects, and users.  
You can create projects, assign tasks to users, update statuses, and view reports — all stored locally in a JSON file.

---

## 🚀 Features

- **Projects**: Add, list, and delete projects.
- **Users**: Add and list users (roles: `member` or `manager`).
- **Tasks**:
  - Add tasks with title, description, priority (`low`, `medium`, `high`), due date, and tags.
  - Assign tasks to projects or users.
  - Update task details and change status (`todo`, `in-progress`, `done`).
  - Delete tasks safely.
- **Reports**:
  - List tasks by project, user, or filters.
  - View upcoming tasks and overdue tasks.
  - Check project progress and user workload.

---

## 📂 Project Structure
```
Task-Manager-OOP/
│
├─ data/
│   └─ data.json          # Stores all data
│
├─ models.py             # Task, Project, User models
├─ manager.py            # TaskManager class with core logic
├─ storage.py            # Load and save data to JSON
├─ utils.py              # Helper functions for safe input & parsing
├─ main.py               # CLI entry point
│
└─ tests/                # Pytest test suite
    ├─ conftest.py
    ├─ test_models.py
    ├─ test_manager_crud.py
    ├─ test_manager_queries.py
    ├─ test_storage.py
    ├─ test_utils.py
    └─ test_cli.py
```
---

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/TTanoz/Task-Manager-OOP.git
   cd Task-Manager-OOP
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On macOS/Linux
   venv\Scripts\activate      # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

Run the CLI:
```bash
python main.py
```

Sample menu:
```
==== Task Manager ====
1. Add User
2. Add Project
3. Add Task
4. List Users
5. List Projects
6. List Tasks
7. Update Task
8. Change Task Status
9. Assign Task to User
10. Delete Task
11. Save & Exit
```

---

## 🧪 Running Tests

Run all tests:
```bash
pytest -vv
```

---

## 📌 Tech Stack
- Python 3.11+
- `pytest` for testing
- JSON for data persistence

---

## 📜 License
This project is licensed under the [MIT License](LICENSE).

---

## ✨ Author
**[TTanoz](https://github.com/TTanoz)**  
For learning and demonstration purposes — feel free to fork and experiment!
