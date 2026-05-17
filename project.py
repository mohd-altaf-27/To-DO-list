import csv
import os
from datetime import datetime
import tabulate

FIELDNAMES = ["id", "title", "description", "due_date", "status"]

# Read Tasks
def read_tasks():
    with open("tasks.csv", mode="r") as file:
        return list(csv.DictReader(file))

# Write Tasks
def write_tasks(tasks):
    with open("tasks.csv", mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(tasks)

# Add Task
def add_task():
    tasks = read_tasks()
    task_id = str(len(tasks) + 1)
    title = input("Enter task title: ")
    description = input("Enter description: ")
    due_input = input("Enter due date & time (YYYY-MM-DD HH:MM): ")
    try:
        due_date = datetime.strptime(due_input, "%Y-%m-%d %H:%M")
    except ValueError:
        print("❌ Invalid date format!")
        return
    new_task = {
        "id": task_id,
        "title": title,
        "description": description,
        "due_date": due_date.strftime("%Y-%m-%d %H:%M"),
        "status": "Pending"
    }
    tasks.append(new_task)
    write_tasks(tasks)
    rank_tasks_by_due_date()
    print("✅ Task added successfully!")

# Update Task
def update_task():
    tasks = read_tasks()
    task_id = input("Enter task ID to update: ")

    found = False
    for task in tasks:
        if task["id"] == task_id:
            print(f"Current Status: {task['status']}")
            new_status = input("Enter new status (Pending/Done): ")
            if new_status not in ["Pending", "Done"]:
                print("❌ Invalid status!")
                return
            task["status"] = new_status
            found = True
            break
    if found:
        write_tasks(tasks)
        print("✅ Task updated successfully!")
    else:
        print("❌ Task not found!")

# Delete Task
def delete_task():
    tasks = read_tasks()
    task_id = input("Enter task ID to delete: ")

    new_tasks = [task for task in tasks if task["id"] != task_id]

    if len(new_tasks) == len(tasks):
        print("❌ Task not found!")
    else:
        write_tasks(new_tasks)
        rank_tasks_by_due_date()
        print("Task deleted successfully!")

# Show Reminders
def show_reminders():
    tasks = read_tasks()
    now = datetime.now()
    print("\n🔔Reminder:\n")
    for task in tasks:
        due_time = datetime.strptime(task["due_date"], "%Y-%m-%d %H:%M")
        if task["status"] == "Pending":
            if due_time > now:
                time_left = due_time - now
                total_seconds = int(time_left.total_seconds())
                days = total_seconds // (24 * 3600)
                hours = (total_seconds % (24 * 3600)) // 3600
                minutes = (total_seconds % 3600) // 60
                print(f"‼️ {task['title']}")
                print(f"TIME RIGHT NOW:{now}")
                print(f"Time left: {days}days|{hours}hours|{minutes}minutes\n")
            else:
                print(f"{task['title']} is OVERDUE!\n")

# View All Tasks
def view_tasks():
    tasks = read_tasks()
    if not tasks:
        print("No tasks available.")
        return
    print("\n📋 All Tasks:\n")
    tasks.sort(key=lambda task:datetime.strptime(task["due_date"], "%Y-%m-%d %H:%M"))
    print(tabulate.tabulate(tasks, headers="keys", tablefmt="rounded_grid"))

#ranking tasks
def rank_tasks_by_due_date():
    tasks = read_tasks()
    tasks.sort(key=lambda task: task["due_date"])
    for index, task in enumerate(tasks, start=1):
        task["id"] = str(index)
    write_tasks(tasks)

# Main Menu
def main():
    #initialize_file()
    while True:
        print("\n====== TASK MANAGER ======")
        print("1. Add Task")
        print("2. Update Task")
        print("3. Delete Task")
        print("4. Show Reminders")
        print("5. View All Tasks")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            update_task()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            show_reminders()
        elif choice == "5":
            view_tasks()
        elif choice == "6":
            print("Goodbye!!!")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    main()
