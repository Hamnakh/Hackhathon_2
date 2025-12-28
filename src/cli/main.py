"""
Main CLI interface for the Todo application.

This module provides the command-line interface for the Todo application,
allowing users to interact with their tasks.
"""
import sys
from src.services.task_manager import TaskManager


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\n" + "="*40)
    print("TODO APPLICATION")
    print("="*40)
    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Complete/Incomplete")
    print("6. Exit")
    print("-"*40)


def get_user_choice():
    """
    Get the user's menu choice.
    
    Returns:
        str: The user's choice as a string
    """
    return input("Enter your choice (1-6): ").strip()


def add_task_ui(task_manager: TaskManager):
    """
    Handle the UI for adding a new task.
    
    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    
    if not title:
        print("Error: Task title is required.")
        return
    
    description = input("Enter task description (optional, press Enter to skip): ").strip()
    description = description if description else None
    
    try:
        task = task_manager.create_task(title, description)
        print(f"Task added successfully with ID {task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def view_tasks_ui(task_manager: TaskManager):
    """
    Handle the UI for viewing all tasks.
    
    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    print("\n--- Task List ---")
    tasks = task_manager.list_tasks()
    
    if not tasks:
        print("No tasks available.")
        return
    
    for task in tasks:
        status = "✓" if task.completed else "○"
        print(f"{status} [{task.id}] {task.title}")
        if task.description:
            print(f"    Description: {task.description}")
        print()


def update_task_ui(task_manager: TaskManager):
    """
    Handle the UI for updating an existing task.
    
    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    print("\n--- Update Task ---")
    try:
        task_id = int(input("Enter task ID to update: ").strip())
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return
    
    # Check if task exists
    task = task_manager.get_task(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} not found.")
        return
    
    print(f"Current task: {task}")
    
    new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
    new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
    
    # Use None for values we don't want to update, use current values if empty string provided
    title_update = new_title if new_title else None
    if new_title == "":  # User pressed enter to keep current
        title_update = task.title
    
    desc_update = new_description if new_description else None
    if new_description == "":  # User pressed enter to keep current
        desc_update = task.description
    
    updated_task = task_manager.update_task(task_id, title_update, desc_update)
    if updated_task:
        print("Task updated successfully!")
    else:
        print("Error updating task.")


def delete_task_ui(task_manager: TaskManager):
    """
    Handle the UI for deleting a task.
    
    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    print("\n--- Delete Task ---")
    try:
        task_id = int(input("Enter task ID to delete: ").strip())
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return
    
    success = task_manager.delete_task(task_id)
    if success:
        print(f"Task with ID {task_id} deleted successfully.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def toggle_task_ui(task_manager: TaskManager):
    """
    Handle the UI for toggling a task's completion status.
    
    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    print("\n--- Toggle Task Completion ---")
    try:
        task_id = int(input("Enter task ID to toggle: ").strip())
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return
    
    task = task_manager.toggle_completion(task_id)
    if task:
        status = "completed" if task.completed else "incomplete"
        print(f"Task with ID {task_id} marked as {status}.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def main():
    """
    Main function to run the Todo application CLI.
    """
    task_manager = TaskManager()
    print("Welcome to the Todo Application!")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == "1":
            add_task_ui(task_manager)
        elif choice == "2":
            view_tasks_ui(task_manager)
        elif choice == "3":
            update_task_ui(task_manager)
        elif choice == "4":
            delete_task_ui(task_manager)
        elif choice == "5":
            toggle_task_ui(task_manager)
        elif choice == "6":
            print("Thank you for using the Todo Application. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()