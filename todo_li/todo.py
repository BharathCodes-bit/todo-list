# todo.py
# Functions for managing tasks

def add_task(tasks, title):
    """Add a new task to the list."""
    task = {"title": title, "done": False}
    tasks.append(task)
    print(f"Task added: {title}")

def list_tasks(tasks):
    """Display all tasks with their status."""
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else "✗"
        print(f"{i}. [{status}] {task['title']}")

def mark_done(tasks, index):
    """Mark a task as done."""
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print(f"Marked as done: {tasks[index]['title']}")
    else:
        print("Invalid task number.")

def delete_task(tasks, index):
    """Delete a task from the list."""
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f"Deleted task: {removed['title']}")
    else:
        print("Invalid task number.")