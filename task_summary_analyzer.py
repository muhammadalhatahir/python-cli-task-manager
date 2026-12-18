"""Collect task information and analyze task progress."""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Read and validate a non-negative task count."""
    while True:
        try:
            count = int(input("How many tasks do you want to analyze? ").strip())
            if count >= 0:
                return count
            print("Please enter zero or a positive whole number.")
        except ValueError:
            print("Invalid number. Enter a whole number.")


def get_non_empty_title():
    """Read a task title that is not empty."""
    while True:
        title = input("Task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty. Please try again.")


def get_valid_choice(prompt, options):
    """Read a value that matches one of the supplied options."""
    while True:
        value = input(prompt).strip().title()
        if value in options:
            return value
        print("Invalid choice. Available options:", ", ".join(options))


def collect_tasks(count):
    """Collect task dictionaries from the user."""
    tasks = []
    for index in range(1, count + 1):
        print(f"\n--- Task {index} of {count} ---")
        title = get_non_empty_title()
        category = get_valid_choice(f"Category ({'/'.join(CATEGORIES)}): ", CATEGORIES)
        status = get_valid_choice(f"Status ({'/'.join(STATUSES)}): ", STATUSES)
        tasks.append({"title": title, "category": category, "status": status})
    return tasks


def generate_report(tasks):
    """Calculate and display task progress statistics."""
    total = len(tasks)
    completed = [task for task in tasks if task["status"] == "Completed"]
    pending = [task for task in tasks if task["status"] == "Pending"]
    percentage = len(completed) / total * 100 if total else 0.0
    print("\n========== TASK PROGRESS REPORT ==========")
    print(f"Total tasks: {total}\nCompleted tasks: {len(completed)}\nPending tasks: {len(pending)}")
    print("\nTasks by category:")
    for category in CATEGORIES:
        amount = sum(task["category"] == category for task in tasks)
        print(f"{category}: {amount}")
    print(f"\nTask completion: {percentage:.1f}%")
    print("\nPending tasks:")
    for task in pending:
        print(f"- {task['title']} ({task['category']})")
    if not pending:
        print("None")
    print("\nCompleted tasks:")
    for task in completed:
        print(f"- {task['title']} ({task['category']})")
    if not completed:
        print("None")


def main():
    """Run the independent task summary analyzer."""
    print("===== TASK SUMMARY AND PROGRESS ANALYZER =====")
    tasks = collect_tasks(get_task_count())
    generate_report(tasks)


if __name__ == "__main__":
    main()
