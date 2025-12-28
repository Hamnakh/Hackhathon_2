"""
Integration tests for the update task CLI flow.

This module tests the integration between the CLI interface and
the TaskManager service when updating tasks.
"""
import io
import sys
from unittest.mock import patch
from src.services.task_manager import TaskManager
from src.cli.main import update_task_ui


class TestUpdateTaskCLI:
    """Test cases for the update task CLI flow."""
    
    def test_update_task_cli_title_only_success(self):
        """Test successfully updating only the task title through CLI."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        # Simulate user input: task ID, new title, keep current description
        user_inputs = ["1", "New Title", ""]  # ID, new title, press Enter to keep current description
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                update_task_ui(task_manager)
        
        # Verify the task was updated correctly
        updated_task = task_manager.get_task(1)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original description"
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "Task updated successfully" in output
    
    def test_update_task_cli_description_only_success(self):
        """Test successfully updating only the task description through CLI."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        # Simulate user input: task ID, keep current title, new description
        user_inputs = ["1", "", "New Description"]  # ID, press Enter to keep current title, new description
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                update_task_ui(task_manager)
        
        # Verify the task was updated correctly
        updated_task = task_manager.get_task(1)
        assert updated_task is not None
        assert updated_task.title == "Original Title"
        assert updated_task.description == "New Description"
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "Task updated successfully" in output
    
    def test_update_task_cli_both_title_and_description_success(self):
        """Test successfully updating both title and description through CLI."""
        task_manager = TaskManager()
        task = task_manager.create_task("Original Title", "Original description")
        
        # Simulate user input: task ID, new title, new description
        user_inputs = ["1", "New Title", "New Description"]  # ID, new title, new description
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                update_task_ui(task_manager)
        
        # Verify the task was updated correctly
        updated_task = task_manager.get_task(1)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "Task updated successfully" in output
    
    def test_update_task_cli_invalid_id(self):
        """Test error handling when updating a task with invalid ID."""
        task_manager = TaskManager()
        task_manager.create_task("Existing Task", "Description")
        
        # Simulate user input: invalid task ID
        user_inputs = ["999", "New Title", "New Description"]  # non-existent task ID
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                update_task_ui(task_manager)
        
        # Verify no task was changed
        existing_task = task_manager.get_task(1)
        assert existing_task is not None
        assert existing_task.title == "Existing Task"
        assert existing_task.description == "Description"
        
        # Verify error message was printed
        output = captured_output.getvalue()
        assert "not found" in output
    
    def test_update_task_cli_non_numeric_id(self):
        """Test error handling when user enters non-numeric task ID."""
        task_manager = TaskManager()
        task_manager.create_task("Existing Task", "Description")
        
        # Simulate user input: non-numeric task ID
        user_inputs = ["abc", "New Title", "New Description"]  # non-numeric input
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                update_task_ui(task_manager)
        
        # Verify no task was changed
        existing_task = task_manager.get_task(1)
        assert existing_task is not None
        assert existing_task.title == "Existing Task"
        assert existing_task.description == "Description"
        
        # Verify error message was printed
        output = captured_output.getvalue()
        assert "Invalid task ID" in output