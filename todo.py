
import json

# Load tasks from the JSON file
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
            if isinstance(tasks, list):
                return tasks
            print("Invalid task data. Starting with an empty list.")
            return []

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Tasks file is empty or invalid.")
        return []

    except OSError:
        print("Unable to read the tasks file.")
        return []


# Save tasks into the JSON file
def save_tasks(tasks):
    try:
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)
        return True

    except OSError:
        print("Unable to save tasks.")
        return False


# Add a new task
def add_task(tasks):
    task_name = input("Enter your task: ").strip()

    if task_name == "":
        print("Task cannot be empty.")
        return

    task = {
        "name": task_name,
        "completed": False
    }

    tasks.append(task)

    if save_tasks(tasks):
        print("Task added successfully!")


# View all tasks
def view_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\n======= YOUR TASKS =======")

    for i in range(len(tasks)):
        if tasks[i]["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(
            str(i + 1) + ". " +
            tasks[i]["name"] + " - " + status
        )

    print("==========================")


# Mark a task as completed
def complete_task(tasks):
    view_tasks(tasks)

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to complete: "))

        if number < 1 or number > len(tasks):
            print("Invalid task number.")
            return

        if tasks[number - 1]["completed"]:
            print("This task is already completed.")
            return

        tasks[number - 1]["completed"] = True

        if save_tasks(tasks):
            print("Task completed successfully!")

    except ValueError:
        print("Please enter a valid number.")


# Delete a task
def delete_task(tasks):
    view_tasks(tasks)

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if number < 1 or number > len(tasks):
            print("Invalid task number.")
            return

        removed_task = tasks.pop(number - 1)

        if save_tasks(tasks):
            print("Deleted task:", removed_task["name"])

    except ValueError:
        print("Please enter a valid number.")
