"""
Integration tests for the toggle completion CLI flow.

This module tests the integration between the CLI interface and
the TaskManager service when toggling task completion status.
"""
import io
import sys
from unittest.mock import patch
from src.services.task_manager import TaskManager
from src.cli.main import toggle_task_ui


class TestToggleTaskCLI:
    """Test cases for the toggle task completion CLI flow."""
    
    def test_toggle_task_cli_success_complete(self):
        """Test successfully toggling a task from incomplete to complete."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task")
        
        # Ensure task starts as incomplete
        assert task.completed is False
        
        # Simulate user input for task ID
        user_inputs = ["1"]  # task ID
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                toggle_task_ui(task_manager)
        
        # Verify the task is now complete
        assert task.completed is True
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "marked as complete" in output
    
    def test_toggle_task_cli_success_incomplete(self):
        """Test successfully toggling a task from complete to incomplete."""
        task_manager = TaskManager()
        task = task_manager.create_task("Test Task")
        
        # First, mark the task as complete
        task_manager.toggle_completion(task.id)
        assert task.completed is True
        
        # Simulate user input for task ID
        user_inputs = ["1"]  # task ID
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                toggle_task_ui(task_manager)
        
        # Verify the task is now incomplete
        assert task.completed is False
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "marked as incomplete" in output
    
    def test_toggle_task_cli_invalid_id(self):
        """Test error handling when toggling completion for invalid task ID."""
        task_manager = TaskManager()
        task_manager.create_task("Test Task")
        
        # Simulate user input for invalid task ID
        user_inputs = ["999"]  # non-existent task ID
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                toggle_task_ui(task_manager)
        
        # Verify the existing task is unchanged
        existing_task = task_manager.get_task(1)
        assert existing_task is not None
        assert existing_task.completed is False
        
        # Verify error message was printed
        output = captured_output.getvalue()
        assert "not found" in output
    
    def test_toggle_task_cli_non_numeric_id(self):
        """Test error handling when user enters non-numeric task ID."""
        task_manager = TaskManager()
        task_manager.create_task("Test Task")
        
        # Simulate user input for non-numeric task ID
        user_inputs = ["abc"]  # non-numeric input
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                toggle_task_ui(task_manager)
        
        # Verify no task was changed
        existing_task = task_manager.get_task(1)
        assert existing_task is not None
        assert existing_task.completed is False
        
        # Verify error message was printed
        output = captured_output.getvalue()
        assert "Invalid task ID" in output