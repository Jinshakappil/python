import json
from pathlib import Path

TASKS_FILE = Path("d:/New folder/py/tasks.json")

def load_tasks():
    """Load tasks from the JSON file."""
    if not TASKS_FILE.exists():
        return []
    try:
        content = TASKS_FILE.read_text()
        return json.loads(content)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    """Save the current task list to the JSON file."""
    try:
        TASKS_FILE.write_text(json.dumps(tasks, indent=4))
    except IOError as e:
        print(f"Error saving tasks: {e}")

def show_tasks(tasks):
    """Display the current list of tasks."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\n--- Current Tasks ---")
    for index, task in enumerate(tasks, start=1):
        status = "[X]" if task['completed'] else "[ ]"
        print(f"{index}. {status} {task['description']}")

def add_task(tasks):
    """Prompt the user and add a new task."""
    description = input("Enter the task description: ").strip()
    if description:
        tasks.append({"description": description, "completed": False})
        save_tasks(tasks)
        print("Task added successfully.")
    else:
        print("Task description cannot be empty.")

def complete_task(tasks):
    """Mark a specific task as completed."""
    show_tasks(tasks)
    if not tasks: return
    
    try:
        choice = int(input("\nEnter the task number to mark as complete: "))
        tasks[choice - 1]['completed'] = True
        save_tasks(tasks)
        print("Task updated.")
    except (ValueError, IndexError):
        print("Invalid task number.")

def remove_task(tasks):
    """Remove a task from the list."""
    show_tasks(tasks)
    if not tasks: return

    try:
        choice = int(input("\nEnter the task number to remove: "))
        removed = tasks.pop(choice - 1)
        save_tasks(tasks)
        print(f"Removed: {removed['description']}")
    except (ValueError, IndexError):
        print("Invalid task number.")

def main():
    """Main application loop."""
    tasks = load_tasks()
    
    while True:
        print("\n--- To-Do List CLI ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task Complete")
        print("4. Remove Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()
        
        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            remove_task(tasks)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid selection. Please choose 1-5.")

if __name__ == "__main__":
    main()