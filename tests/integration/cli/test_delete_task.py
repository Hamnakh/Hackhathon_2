"""
Integration tests for the delete task CLI flow.

This module tests the integration between the CLI interface and
the TaskManager service when deleting tasks.
"""
import io
import sys
from unittest.mock import patch
from src.services.task_manager import TaskManager
from src.cli.main import delete_task_ui


class TestDeleteTaskCLI:
    """Test cases for the delete task CLI flow."""
    
    def test_delete_task_cli_success(self):
        """Test successfully deleting a task through the CLI."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task", "Description")
        
        # Verify task exists before deletion
        assert task_manager.get_task(task.id) is not None
        assert len(task_manager.list_tasks()) == 1
        
        # Simulate user input for task ID
        user_inputs = ["1"]  # task ID
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                delete_task_ui(task_manager)
        
        # Verify the task was deleted
        assert task_manager.get_task(task.id) is None
        assert len(task_manager.list_tasks()) == 0
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "deleted successfully" in output
    
    def test_delete_task_cli_multiple_tasks_delete_one(self):
        """Test deleting one task out of multiple through the CLI."""
        task_manager = TaskManager()
        task1 = task_manager.create_task("Task 1", "Description 1")
        task2 = task_manager.create_task("Task 2", "Description 2")
        task3 = task_manager.create_task("Task 3", "Description 3")
        
        # Verify all tasks exist
        assert len(task_manager.list_tasks()) == 3
        
        # Simulate user input to delete the second task
        user_inputs = ["2"]  # task ID
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                delete_task_ui(task_manager)
        
        # Verify only the second task was deleted
        assert task_manager.get_task(task1.id) is not None
        assert task_manager.get_task(task2.id) is None  # Should be deleted
        assert task_manager.get_task(task3.id) is not None
        assert len(task_manager.list_tasks()) == 2
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "deleted successfully" in output
    
    def test_delete_task_cli_invalid_id(self):
        """Test error handling when deleting a task with invalid ID."""
        task_manager = TaskManager()
        task_manager.create_task("Existing Task", "Description")
        
        # Verify task exists before deletion attempt
        assert task_manager.get_task(1) is not None
        assert len(task_manager.list_tasks()) == 1
        
        # Simulate user input for invalid task ID
        user_inputs = ["999"]  # non-existent task ID
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                delete_task_ui(task_manager)
        
        # Verify no task was deleted
        assert task_manager.get_task(1) is not None
        assert len(task_manager.list_tasks()) == 1
        
        # Verify error message was printed
        output = captured_output.getvalue()
        assert "not found" in output
    
    def test_delete_task_cli_non_numeric_id(self):
        """Test error handling when user enters non-numeric task ID."""
        task_manager = TaskManager()
        task_manager.create_task("Existing Task", "Description")
        
        # Simulate user input for non-numeric task ID
        user_inputs = ["abc"]  # non-numeric input
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                delete_task_ui(task_manager)
        
        # Verify no task was deleted
        assert task_manager.get_task(1) is not None
        assert len(task_manager.list_tasks()) == 1
        
        # Verify error message was printed
        output = captured_output.getvalue()
        assert "Invalid task ID" in output