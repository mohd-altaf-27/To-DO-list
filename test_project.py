import csv
import pytest
from datetime import datetime
import task_manager


# Test initialize_file
def test_initialize_file(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.csv"

    monkeypatch.setattr(task_manager, "FILE_NAME", str(test_file))
    task_manager.initialize_file()

    assert test_file.exists()

    with open(test_file) as f:
        reader = csv.reader(f)
        header = next(reader)

    assert header == task_manager.FIELDNAMES


# Test add_task
def test_add_task(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.csv"
    monkeypatch.setattr(task_manager, "FILE_NAME", str(test_file))

    task_manager.initialize_file()

    inputs = iter([
        "Test Task",
        "Test Description",
        "2030-01-01 10:00"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    task_manager.add_task()

    tasks = task_manager.read_tasks()

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Test Task"
    assert tasks[0]["status"] == "Pending"


# Test update_task
def test_update_task(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.csv"
    monkeypatch.setattr(task_manager, "FILE_NAME", str(test_file))

    task_manager.initialize_file()

    tasks = [{
        "id": "1",
        "title": "Task1",
        "description": "Desc",
        "due_date": "2030-01-01 10:00",
        "status": "Pending"
    }]

    task_manager.write_tasks(tasks)

    inputs = iter(["1", "Done"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    task_manager.update_task()

    tasks = task_manager.read_tasks()

    assert tasks[0]["status"] == "Done"


# Test delete_task
def test_delete_task(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.csv"
    monkeypatch.setattr(task_manager, "FILE_NAME", str(test_file))

    task_manager.initialize_file()

    tasks = [{
        "id": "1",
        "title": "Task1",
        "description": "Desc",
        "due_date": "2030-01-01 10:00",
        "status": "Pending"
    }]

    task_manager.write_tasks(tasks)

    monkeypatch.setattr("builtins.input", lambda _: "1")

    task_manager.delete_task()

    tasks = task_manager.read_tasks()

    assert len(tasks) == 0


# Test ranking function
def test_rank_tasks(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.csv"
    monkeypatch.setattr(task_manager, "FILE_NAME", str(test_file))

    task_manager.initialize_file()

    tasks = [
        {"id": "1","title": "B","description": "d","due_date": "2030-01-02 10:00","status": "Pending"},
        {"id": "2","title": "A","description": "d","due_date": "2030-01-01 10:00","status": "Pending"}
    ]

    task_manager.write_tasks(tasks)

    task_manager.rank_tasks_by_due_date()

    tasks = task_manager.read_tasks()

    assert tasks[0]["id"] == "1"
    assert tasks[0]["title"] == "A"
