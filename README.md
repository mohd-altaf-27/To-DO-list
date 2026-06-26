# 📋 CLI Task Manager — Python To-Do List Application

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Data_Storage-CSV-4E9A06?logo=csv&logoColor=white" alt="CSV" />
  <img src="https://img.shields.io/badge/UI-Tabulate-1F8EFA" alt="Tabulate" />
  <img src="https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest&logoColor=white" alt="Pytest" />
</p>

A command-line interface (CLI) application built in Python for managing daily tasks and schedules. The application stores tasks in a flat-file CSV database, automatically ranks them by their due date, and provides a countdown reminder for upcoming deadlines.

---

## 📖 Table of Contents

- [What Is This Project?](#-what-is-this-project)
- [Key Features](#-key-features)
- [How Technologies Are Used](#-how-technologies-are-used)
- [Database Schema (CSV Structure)](#-database-schema-csv-structure)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Available Commands / Options](#-available-commands--options)
- [Testing](#-testing)
- [License](#-license)

---

## 🎯 What Is This Project?

This project is a lightweight, efficient **Command-Line Task Manager** designed for students, developers, and professionals who prefer working in a terminal environment. 

Unlike basic task managers, this tool automatically sorts tasks chronologically by their due dates and updates their unique IDs accordingly. Additionally, it features an intelligent reminder system that calculates the exact time left (in days, hours, and minutes) for pending tasks, and highlights overdue tasks.

---

## 🌟 Key Features

| Feature | Description |
|---|---|
| **Add Task** | Prompts for a title, description, and due date. Validates the date input format (`YYYY-MM-DD HH:MM`) and automatically inserts the task. |
| **Chronological Ranking** | Automatically sorts all tasks by due date upon creation or deletion, assigning sequential IDs (`1`, `2`, `3`...) so the most urgent tasks are always at the top. |
| **Update Status** | Allows marking tasks as either `Pending` or `Done` by entering their respective ID. |
| **Delete Task** | Removes a task by ID, then automatically re-indexes and re-ranks the remaining tasks. |
| **Countdown Reminders** | Displays real-time countdowns (days, hours, minutes) for all pending tasks or flags them as `OVERDUE!` if the deadline has passed. |
| **Tabular View** | Displays tasks in a beautifully formatted, structured table using the `tabulate` library. |

---

## 🛠️ How Technologies Are Used

This project relies on Python's robust standard library and key third-party packages to deliver a clean, functional experience:

### 1. Core Logic & Runtime
* **Python 3**: Serves as the programming language for the entire application, running the terminal-based main loop and parsing user commands.

### 2. Data Persistence (No-SQL Flat File)
* **CSV Module (Standard Library)**: Used to read and write task data in a structured tabular format to a local file (`tasks.csv`).
  * `csv.DictReader` parses stored tasks into Python dictionaries for in-memory manipulation.
  * `csv.DictWriter` handles writing updated and sorted task list back to the disk, preserving column headers (`id`, `title`, `description`, `due_date`, `status`).

### 3. Date & Time Calculations
* **Datetime Module (Standard Library)**: Powers all scheduling logic.
  * `datetime.strptime()` parses date strings input by the user to validate the expected `YYYY-MM-DD HH:MM` format.
  * `datetime.now()` retrieves the current system time to compare against task due dates.
  * `timedelta` objects are calculated (`due_time - now`) to compute the remaining days, hours, and minutes dynamically.

### 4. Terminal UI Layout
* **Tabulate Library**: Formats the in-memory array of task dictionaries into a clean CLI grid representation.
  * Uses the `rounded_grid` table format to render headers and borders, making task lists highly readable directly in the console.

### 5. Automated Testing
* **Pytest**: Used for unit testing the core functions (adding, updating, deleting, and ranking tasks).
  * Employs `monkeypatch` to simulate CLI user input.
  * Employs the `tmp_path` fixture to isolate database read/write actions during testing, avoiding modification of the production `tasks.csv` file.

---

## 📊 Database Schema (CSV Structure)

The tasks are persisted in `tasks.csv` using the following schema:

| Column Name | Data Type | Description | Example |
|---|---|---|---|
| `id` | Integer (String) | Chronological rank ID (re-assigned sequentially) | `1` |
| `title` | String | A short summary of the task | `Complete CS50 Project` |
| `description` | String | Detailed notes about the task | `Write README.md and push to GitHub` |
| `due_date` | Datetime String | Target completion date & time (`YYYY-MM-DD HH:MM`) | `2026-06-30 23:59` |
| `status` | String | Current completion state (`Pending` or `Done`) | `Pending` |

---

## 📂 Project Structure

```text
To-DO-list/
├── .devcontainer.json      # VS Code development container configuration
├── .vscode/                # Editor settings and configurations
│   └── settings.json
├── tasks.csv               # CSV file where tasks are persisted (auto-created)
├── project.py              # Main application containing UI loop and core functions
├── test_project.py         # Pytest test suite for validating functions
└── README.md               # Project documentation (this file)
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+** installed on your system.
- **pip** (Python package installer).

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/mohd-altaf-27/To-DO-list.git
   cd To-DO-list
   ```

2. **Install dependencies**:
   This project uses `tabulate` for terminal formatting and `pytest` for running unit tests.
   ```bash
   pip install tabulate pytest
   ```

3. **Run the application**:
   ```bash
   python project.py
   ```

---

## 🎮 Available Commands / Options

When running the application, you will be presented with a persistent CLI menu:

```text
====== TASK MANAGER ======
1. Add Task
2. Update Task
3. Delete Task
4. Show Reminders
5. View All Tasks
6. Exit
Choose option: 
```

### Option Walkthrough
* **`1` (Add Task)**: Inputs details for a new task. The date must follow the `YYYY-MM-DD HH:MM` format.
* **`2` (Update Task)**: Prompts for the ID of the target task and its new status (`Pending` or `Done`).
* **`3` (Delete Task)**: Removes a task completely. Other tasks are automatically re-indexed.
* **`4` (Show Reminders)**: Displays countdowns or overdue notices for pending tasks.
* **`5` (View All Tasks)**: Generates a table displaying all tasks, sorted from the closest deadline to the furthest.
* **`6` (Exit)**: Closes the application.

---

## 🧪 Testing

The application includes a comprehensive test suite in `test_project.py`. 

To run tests:
```bash
pytest test_project.py
```

The tests validate:
- Adding a task and checking its default attributes.
- Updating task status.
- Deleting tasks and ensuring ID re-allocation.
- Chronological sorting/ranking algorithm correctness.

---

## 📄 License

This project is open-source and available under the MIT License.
