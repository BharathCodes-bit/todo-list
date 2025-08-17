# main.py
# Entry point for the CLI To-Do List App

from todo import add_task, list_tasks, mark_done, delete_task
from storage import load_tasks, save_tasks

def main():
    tasks = load_tasks()

    while True:
        print("\nTo-Do List Menu:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            title = input("Enter task title: ")
            add_task(tasks, title)
        elif choice == '2':
            list_tasks(tasks)
        elif choice == '3':
            index = int(input("Enter task number to mark as done: ")) - 1
            mark_done(tasks, index)
        elif choice == '4':
            index = int(input("Enter task number to delete: ")) - 1
            delete_task(tasks, index)
        elif choice == '5':
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()