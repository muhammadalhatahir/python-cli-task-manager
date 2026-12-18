"""Interactive CLI Task Manager."""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_non_empty_input(prompt):
    """Return non-empty user input."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def choose_category():
    """Ask for and return a valid task category."""
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        choice = input("Select category: ").strip().title()
        if choice in CATEGORIES:
            return choice
        print("Invalid category. Choose Study, Work, Personal, or Health.")


def find_task_by_id(tasks, task_id):
    """Find a task by its unique ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def add_task(tasks, next_id):
    """Collect task details and add a new pending task."""
    print("\n--- Add New Task ---")
    title = get_non_empty_input("Task title: ")
    description = get_non_empty_input("Task description: ")
    category = choose_category()
    tasks.append({"id": next_id, "title": title, "description": description,
                  "category": category, "status": "Pending"})
    print(f"Task added successfully. Task ID: {next_id}")
    return next_id + 1


def display_task(task):
    """Print all details for one task."""
    print(f"\nTask ID: {task['id']}\nTitle: {task['title']}\nDescription: {task['description']}\nCategory: {task['category']}\nStatus: {task['status']}")


def display_all_tasks(tasks):
    """Display every task or an empty-list message."""
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        display_task(task)


def search_task(tasks):
    """Search for a task by ID or exact title."""
    query = input("Enter task ID or title: ").strip()
    if not query:
        print("Search value cannot be empty.")
        return
    if query.isdigit():
        found = find_task_by_id(tasks, int(query))
        matches = [found] if found else []
    else:
        matches = [task for task in tasks if task["title"].casefold() == query.casefold()]
    if matches:
        for task in matches:
            display_task(task)
    else:
        print("Task not found.")


def update_task_status(tasks):
    """Update a task to Pending or Completed."""
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Enter a numeric ID.")
        return
    task = find_task_by_id(tasks, int(raw_id))
    if task is None:
        print("Task ID not found.")
        return
    print("1. Pending\n2. Completed")
    choice = input("Select new status: ").strip()
    if choice not in ("1", "2"):
        print("Invalid status selection.")
        return
    task["status"] = "Pending" if choice == "1" else "Completed"
    print(f"Task {task['id']} status updated to {task['status']}.")


def delete_task(tasks):
    """Delete a task after its ID is validated."""
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Enter a numeric ID.")
        return
    task = find_task_by_id(tasks, int(raw_id))
    if task is None:
        print("Task ID not found.")
        return
    tasks.remove(task)
    print(f"Task {task['id']} - {task['title']} deleted successfully.")


def display_by_category(tasks):
    """Display tasks belonging to a selected category."""
    category = choose_category()
    matches = [task for task in tasks if task["category"] == category]
    if not matches:
        print(f"No tasks found in the {category} category.")
        return
    for task in matches:
        display_task(task)


def count_tasks(tasks):
    """Display total, pending, and completed task counts."""
    total = len(tasks)
    pending = sum(task["status"] == "Pending" for task in tasks)
    completed = sum(task["status"] == "Completed" for task in tasks)
    print(f"Total tasks: {total}\nPending tasks: {pending}\nCompleted tasks: {completed}")


def display_menu():
    """Print the main application menu."""
    print("\n========== CLI TASK MANAGER ==========")
    print("1. Add a new task\n2. Display all tasks\n3. Search for a task\n4. Update task status\n5. Delete a task\n6. Display tasks by category\n7. Count tasks\n8. Exit")


def main():
    """Run the task manager until the user chooses Exit."""
    tasks = []
    next_id = 1
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            next_id = add_task(tasks, next_id)
        elif choice == "2":
            display_all_tasks(tasks)
        elif choice == "3":
            search_task(tasks)
        elif choice == "4":
            update_task_status(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            display_by_category(tasks)
        elif choice == "7":
            count_tasks(tasks)
        elif choice == "8":
            print("Thank you for using CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu option. Please select a number from 1 to 8.")


if __name__ == "__main__":
    main()
