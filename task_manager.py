import json

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except:
        return []

def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def add_task(task):
    tasks = load_tasks()
    tasks.append({
    "task": task,
    "completed": False
})
    save_tasks(tasks)

def view_tasks():
    tasks = load_tasks()

    if len(tasks) == 0:
        print("No tasks found.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):

            status = "✓" if task["completed"] else "✗"

            print(f"{i}. {task['task']} [{status}]")

def complete_task(task_number):

    tasks = load_tasks()

    if 1 <= task_number <= len(tasks):

        tasks[task_number - 1]["completed"] = True

        save_tasks(tasks)

        print("Task marked as complete!")

    else:
        print("Invalid task number.")

def delete_task(task_number):

    tasks = load_tasks()

    if 1 <= task_number <= len(tasks):

        deleted = tasks.pop(task_number - 1)

        save_tasks(tasks)

        print(f"Deleted: {deleted['task']}")

    else:
        print("Invalid task number.")