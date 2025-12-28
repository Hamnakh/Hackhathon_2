"""
Simple test to verify the application works as expected.
"""
from src.services.task_manager import TaskManager


def test_application_workflow():
    """Test the complete application workflow."""
    # Create a task manager
    tm = TaskManager()
    
    # Add some tasks
    task1 = tm.create_task("Buy groceries", "Milk, bread, eggs")
    task2 = tm.create_task("Walk the dog")
    task3 = tm.create_task("Finish report", "Complete the quarterly report")
    
    print(f"Created {len(tm.list_tasks())} tasks")
    
    # Check the tasks
    tasks = tm.list_tasks()
    assert len(tasks) == 3
    assert tasks[0].title == "Buy groceries"
    assert tasks[1].title == "Walk the dog"
    assert tasks[2].title == "Finish report"
    
    # Update a task
    updated_task = tm.update_task(task1.id, "Buy groceries and cook dinner", "Milk, bread, eggs, chicken")
    assert updated_task.title == "Buy groceries and cook dinner"
    
    # Toggle completion status
    completed_task = tm.toggle_completion(task2.id)
    assert completed_task.completed is True
    
    # Delete a task
    success = tm.delete_task(task3.id)
    assert success is True
    assert len(tm.list_tasks()) == 2
    
    print("All operations completed successfully!")
    print(f"Remaining tasks: {len(tm.list_tasks())}")
    
    for task in tm.list_tasks():
        status = "COMPLETED" if task.completed else "PENDING"
        print(f"[{status}] {task.title}")


if __name__ == "__main__":
    test_application_workflow()