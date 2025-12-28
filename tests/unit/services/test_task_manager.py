"""
Unit tests for the TaskManager service.

This module tests various methods of the TaskManager class.
"""
import pytest
from src.services.task_manager import TaskManager


class TestTaskManagerCreateTask:
    """Test cases for the TaskManager create_task method."""
    
    def test_create_task_success(self):
        """Test creating a task successfully."""
        task_manager = TaskManager()
        
        task = task_manager.create_task("Test Task")
        
        assert task is not None
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description is None
        assert task.completed is False
        
        # Verify the task is stored in the manager
        stored_task = task_manager.get_task(1)
        assert stored_task is not None
        assert stored_task.id == 1
        assert stored_task.title == "Test Task"
    
    def test_create_task_with_description(self):
        """Test creating a task with description."""
        task_manager = TaskManager()
        
        task = task_manager.create_task("Test Task", "A detailed description")
        
        assert task is not None
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "A detailed description"
        assert task.completed is False
    
    def test_create_multiple_tasks_get_sequential_ids(self):
        """Test creating multiple tasks results in sequential IDs."""
        task_manager = TaskManager()
        
        task1 = task_manager.create_task("First Task")
        task2 = task_manager.create_task("Second Task")
        task3 = task_manager.create_task("Third Task")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
    
    def test_create_task_title_validation_error(self):
        """Test that creating a task with empty title raises ValueError."""
        task_manager = TaskManager()
        
        with pytest.raises(ValueError, match="Title must be provided and cannot be empty"):
            task_manager.create_task("")
        
        with pytest.raises(ValueError, match="Title must be provided and cannot be empty"):
            task_manager.create_task("   ")  # Only whitespace
    
    def test_create_task_default_completed_false(self):
        """Test that new tasks are marked as incomplete by default."""
        task_manager = TaskManager()
        
        task = task_manager.create_task("Test Task")
        
        assert task.completed is False


class TestTaskManagerListTasks:
    """Test cases for the TaskManager list_tasks method."""
    
    def test_list_tasks_empty_initially(self):
        """Test that list_tasks returns an empty list when no tasks exist."""
        task_manager = TaskManager()
        
        tasks = task_manager.list_tasks()
        
        assert tasks == []
        assert len(tasks) == 0
    
    def test_list_tasks_single_task(self):
        """Test that list_tasks returns a single task when one exists."""
        task_manager = TaskManager()
        task_manager.create_task("Test Task", "A description")
        
        tasks = task_manager.list_tasks()
        
        assert len(tasks) == 1
        assert tasks[0].title == "Test Task"
        assert tasks[0].description == "A description"
        assert tasks[0].completed is False
    
    def test_list_tasks_multiple_tasks(self):
        """Test that list_tasks returns all tasks when multiple exist."""
        task_manager = TaskManager()
        task_manager.create_task("First Task")
        task_manager.create_task("Second Task", "Description for second")
        task_manager.create_task("Third Task")
        
        tasks = task_manager.list_tasks()
        
        assert len(tasks) == 3
        assert tasks[0].title == "First Task"
        assert tasks[1].title == "Second Task"
        assert tasks[2].title == "Third Task"
        assert tasks[1].description == "Description for second"
    
    def test_list_tasks_returns_copy_not_reference(self):
        """Test that list_tasks returns a copy, not the internal list."""
        task_manager = TaskManager()
        task_manager.create_task("Test Task")
        
        tasks = task_manager.list_tasks()
        original_length = len(tasks)
        
        # Modify the returned list
        if tasks:
            tasks.append("fake_task")
        
        # Internal list should not be affected
        tasks_after_mod = task_manager.list_tasks()
        assert len(tasks_after_mod) == original_length
        assert "fake_task" not in [t.title for t in tasks_after_mod]
    
    def test_list_tasks_after_deletion(self):
        """Test that list_tasks reflects task deletions."""
        task_manager = TaskManager()
        task1 = task_manager.create_task("First Task")
        task_manager.create_task("Second Task")
        
        # Delete the first task
        task_manager.delete_task(task1.id)
        
        tasks = task_manager.list_tasks()
        
        assert len(tasks) == 1
        assert tasks[0].title == "Second Task"
    
    def test_list_tasks_after_updates(self):
        """Test that list_tasks reflects task updates."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title")
        
        # Update the task
        task_manager.update_task(task.id, "Updated Title")
        
        tasks = task_manager.list_tasks()
        
        assert len(tasks) == 1
        assert tasks[0].title == "Updated Title"


class TestTaskManagerToggleCompletion:
    """Test cases for the TaskManager toggle_completion method."""
    
    def test_toggle_completion_task_exists_incomplete_to_complete(self):
        """Test toggling completion status from incomplete to complete."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task")
        
        # Verify initial state
        assert task.completed is False
        
        # Toggle completion
        toggled_task = task_manager.toggle_completion(task.id)
        
        # Verify result
        assert toggled_task is not None
        assert toggled_task.id == task.id
        assert toggled_task.completed is True
        assert task.completed is True  # Original task should be updated too
        
        # Verify through get_task
        retrieved_task = task_manager.get_task(task.id)
        assert retrieved_task is not None
        assert retrieved_task.completed is True
    
    def test_toggle_completion_task_exists_complete_to_incomplete(self):
        """Test toggling completion status from complete to incomplete."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task")
        
        # First, mark as complete
        task_manager.toggle_completion(task.id)
        assert task.completed is True
        
        # Now toggle back to incomplete
        toggled_task = task_manager.toggle_completion(task.id)
        
        # Verify result
        assert toggled_task is not None
        assert toggled_task.id == task.id
        assert toggled_task.completed is False
        assert task.completed is False  # Original task should be updated too
    
    def test_toggle_completion_multiple_tasks(self):
        """Test toggling completion status for multiple tasks."""
        task_manager = TaskManager()
        task1 = task_manager.create_task("Task 1")
        task2 = task_manager.create_task("Task 2")
        task3 = task_manager.create_task("Task 3")
        
        # Verify all start as incomplete
        assert task1.completed is False
        assert task2.completed is False
        assert task3.completed is False
        
        # Toggle first task to complete
        task_manager.toggle_completion(task1.id)
        assert task1.completed is True
        assert task2.completed is False
        assert task3.completed is False
        
        # Toggle second task to complete
        task_manager.toggle_completion(task2.id)
        assert task1.completed is True
        assert task2.completed is True
        assert task3.completed is False
        
        # Toggle first task back to incomplete
        task_manager.toggle_completion(task1.id)
        assert task1.completed is False
        assert task2.completed is True
        assert task3.completed is False
        
        # Toggle third task to complete
        task_manager.toggle_completion(task3.id)
        assert task1.completed is False
        assert task2.completed is True
        assert task3.completed is True
    
    def test_toggle_completion_task_not_found_returns_none(self):
        """Test that toggling completion for a non-existent task returns None."""
        task_manager = TaskManager()
        
        result = task_manager.toggle_completion(999)
        
        assert result is None
    
    def test_toggle_completion_returns_updated_task(self):
        """Test that toggle_completion returns the updated task."""
        task_manager = TaskManager()
        original_task = task_manager.create_task("Test Task")
        
        # Set original task to a specific state first
        toggled_task = task_manager.toggle_completion(original_task.id)
        
        # Verify we get a task object back that is completed
        assert toggled_task is not None
        assert toggled_task.id == original_task.id
        assert toggled_task.completed is True
        assert toggled_task.title == original_task.title
    
    def test_toggle_completion_twice_returns_original_state(self):
        """Test that toggling completion twice returns task to original state."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task")
        
        original_state = task.completed
        
        # Toggle twice
        task_manager.toggle_completion(task.id)
        task_manager.toggle_completion(task.id)
        
        # Task should be back to original state
        assert task.completed == original_state


class TestTaskManagerUpdateTask:
    """Test cases for the TaskManager update_task method."""
    
    def test_update_task_title_success(self):
        """Test updating a task's title successfully."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        updated_task = task_manager.update_task(task.id, "New Title")
        
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original description"  # Should remain unchanged
        assert updated_task.completed is False  # Should remain unchanged
    
    def test_update_task_description_success(self):
        """Test updating a task's description successfully."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        updated_task = task_manager.update_task(task.id, description="New Description")
        
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Should remain unchanged
    
    def test_update_task_both_title_and_description(self):
        """Test updating both title and description successfully."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        updated_task = task_manager.update_task(task.id, "New Title", "New Description")
        
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Should remain unchanged
    
    def test_update_task_only_title_no_description_change(self):
        """Test updating only the title doesn't change the description."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        updated_task = task_manager.update_task(task.id, title="New Title")
        
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original description"
    
    def test_update_task_only_description_no_title_change(self):
        """Test updating only the description doesn't change the title."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        updated_task = task_manager.update_task(task.id, description="New Description")
        
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "Original Title"
        assert updated_task.description == "New Description"
    
    def test_update_task_none_values_keep_original(self):
        """Test that passing None values doesn't change those fields."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        updated_task = task_manager.update_task(task.id, title=None, description=None)
        
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "Original Title"
        assert updated_task.description == "Original description"
    
    def test_update_task_task_not_found_returns_none(self):
        """Test that updating a non-existent task returns None."""
        task_manager = TaskManager()
        task_manager.create_task("Existing Task")
        
        result = task_manager.update_task(999, "New Title")
        
        assert result is None
    
    def test_update_task_empty_title_keeps_original(self):
        """Test that passing empty string for title keeps the original title."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        # Note: In our implementation, empty string means "don't update", not "set to empty"
        # If we want to update to empty, we would need to handle that specifically
        updated_task = task_manager.update_task(task.id, "", "New Description")
        
        assert updated_task is not None
        assert updated_task.title == "Original Title"  # Should keep original
        assert updated_task.description == "New Description"
    
    def test_update_task_completion_status_unchanged(self):
        """Test that updating a task doesn't change its completion status."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title")
        
        # First mark as complete
        task_manager.toggle_completion(task.id)
        assert task.completed is True
        
        # Then update the title
        updated_task = task_manager.update_task(task.id, "New Title")
        
        assert updated_task is not None
        assert updated_task.completed is True  # Should remain completed


class TestTaskManagerDeleteTask:
    """Test cases for the TaskManager delete_task method."""
    
    def test_delete_task_success(self):
        """Test successfully deleting a task."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task", "Description")
        
        # Verify task exists before deletion
        assert task_manager.get_task(task.id) is not None
        assert len(task_manager.list_tasks()) == 1
        
        # Delete the task
        result = task_manager.delete_task(task.id)
        
        # Verify result
        assert result is True
        assert task_manager.get_task(task.id) is None
        assert len(task_manager.list_tasks()) == 0
    
    def test_delete_task_not_found_returns_false(self):
        """Test that deleting a non-existent task returns False."""
        task_manager = TaskManager()
        task_manager.create_task("Existing Task")
        
        result = task_manager.delete_task(999)
        
        assert result is False
        assert len(task_manager.list_tasks()) == 1  # No change to existing tasks
    
    def test_delete_task_multiple_tasks_then_delete_one(self):
        """Test deleting one task out of multiple tasks."""
        task_manager = TaskManager()
        task1 = task_manager.create_task("Task 1")
        task2 = task_manager.create_task("Task 2")
        task3 = task_manager.create_task("Task 3")
        
        # Verify all tasks exist
        assert len(task_manager.list_tasks()) == 3
        assert task_manager.get_task(task1.id) is not None
        assert task_manager.get_task(task2.id) is not None
        assert task_manager.get_task(task3.id) is not None
        
        # Delete the second task
        result = task_manager.delete_task(task2.id)
        
        assert result is True
        assert len(task_manager.list_tasks()) == 2
        assert task_manager.get_task(task1.id) is not None
        assert task_manager.get_task(task2.id) is None  # Should be deleted
        assert task_manager.get_task(task3.id) is not None
    
    def test_delete_task_then_verify_it_cannot_be_accessed(self):
        """Test that a deleted task cannot be accessed anymore."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task")
        
        # Verify task exists
        assert task_manager.get_task(task.id) is not None
        
        # Delete the task
        task_manager.delete_task(task.id)
        
        # Verify task no longer exists
        assert task_manager.get_task(task.id) is None
        
        # Verify it's not returned by list_tasks
        tasks = task_manager.list_tasks()
        task_ids = [t.id for t in tasks]
        assert task.id not in task_ids
    
    def test_delete_task_with_special_characters(self):
        """Test deleting a task with special characters in title and description."""
        task_manager = TaskManager()
        task = task_manager.create_task("Task with @#$%^&*()", "Description with special chars: £¢€")
        
        # Verify task exists
        existing_task = task_manager.get_task(task.id)
        assert existing_task is not None
        assert existing_task.title == "Task with @#$%^&*()"
        assert existing_task.description == "Description with special chars: £¢€"
        
        # Delete the task
        result = task_manager.delete_task(task.id)
        
        assert result is True
        assert task_manager.get_task(task.id) is None
        assert len(task_manager.list_tasks()) == 0
    
    def test_delete_task_twice_second_call_fails(self):
        """Test that deleting the same task twice results in the first call succeeding and the second failing."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task")
        
        # First deletion
        result1 = task_manager.delete_task(task.id)
        assert result1 is True
        assert task_manager.get_task(task.id) is None
        
        # Second deletion (should fail)
        result2 = task_manager.delete_task(task.id)
        assert result2 is False
    
    def test_delete_all_tasks(self):
        """Test deleting all tasks."""
        task_manager = TaskManager()
        task1 = task_manager.create_task("Task 1")
        task2 = task_manager.create_task("Task 2")
        task3 = task_manager.create_task("Task 3")

        assert len(task_manager.list_tasks()) == 3

        # Delete all tasks
        result1 = task_manager.delete_task(task1.id)
        result2 = task_manager.delete_task(task2.id)
        result3 = task_manager.delete_task(task3.id)

        assert result1 is True
        assert result2 is True
        assert result3 is True
        assert len(task_manager.list_tasks()) == 0

    def test_create_task_with_special_characters(self):
        """Test creating a task with special characters in title and description."""
        task_manager = TaskManager()

        special_title = "Task with @#$%^&*() special chars"
        special_description = "Description with: £¢€¥©® ™"

        task = task_manager.create_task(special_title, special_description)

        assert task.title == special_title
        assert task.description == special_description

    def test_create_task_with_unicode_characters(self):
        """Test creating a task with unicode characters."""
        task_manager = TaskManager()

        unicode_title = "Task with ñáéíóú 中文 🌟"
        unicode_description = "Description with多种语言 and emojis 🎉🚀"

        task = task_manager.create_task(unicode_title, unicode_description)

        assert task.title == unicode_title
        assert task.description == unicode_description

    def test_update_task_with_empty_strings(self):
        """Test updating a task with empty strings for title and description."""
        task_manager = TaskManager()
        original_task = task_manager.create_task("Original Title", "Original Description")

        # Update with empty strings (which should be treated as "don't update" in our implementation)
        updated_task = task_manager.update_task(original_task.id, "", "")

        # With our current implementation, empty strings should not change the values
        assert updated_task.title == "Original Title"
        assert updated_task.description == "Original Description"

    def test_get_task_after_multiple_operations(self):
        """Test getting a task after various operations."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original Description")

        # Update the task
        task_manager.update_task(task.id, "Updated Title", "Updated Description")

        # Toggle completion
        task_manager.toggle_completion(task.id)

        # Get the task again
        retrieved_task = task_manager.get_task(task.id)

        assert retrieved_task is not None
        assert retrieved_task.title == "Updated Title"
        assert retrieved_task.description == "Updated Description"
        assert retrieved_task.completed is True

    def test_large_number_of_tasks(self):
        """Test performance with a large number of tasks."""
        task_manager = TaskManager()

        # Create 100 tasks
        for i in range(100):
            task = task_manager.create_task(f"Task {i}", f"Description {i}")
            assert task.id == i + 1  # IDs should be sequential

        # Verify all tasks exist
        tasks = task_manager.list_tasks()
        assert len(tasks) == 100

        # Verify we can get any task by ID
        middle_task = task_manager.get_task(50)
        assert middle_task is not None
        assert middle_task.title == "Task 49"  # 0-indexed in the loop but 1-indexed in ID

        # Update a task in the middle
        updated_task = task_manager.update_task(50, "Updated Task 49")
        assert updated_task is not None
        assert updated_task.title == "Updated Task 49"

        # Toggle completion of another task
        toggled_task = task_manager.toggle_completion(25)
        assert toggled_task is not None
        assert toggled_task.completed is True