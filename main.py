
from todo import (
    load_tasks,
    add_task,
    view_tasks,
    complete_task,
    delete_task
)


# Load previously saved tasks
tasks = load_tasks()


# Main application
while True:

    print("\n")
    print("================================")
    print("      SIMPLE TO-DO LIST")
    print("================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    print("================================")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        complete_task(tasks)

    elif choice == "4":
        delete_task(tasks)

    elif choice == "5":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice. Please enter 1-5.")
