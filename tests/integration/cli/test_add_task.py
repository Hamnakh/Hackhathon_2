"""
Integration tests for the add task CLI flow.

This module tests the integration between the CLI interface and
the TaskManager service when adding tasks.
"""
import io
import sys
from unittest.mock import patch
from src.services.task_manager import TaskManager
from src.cli.main import add_task_ui


class TestAddTaskCLI:
    """Test cases for the add task CLI flow."""
    
    def test_add_task_cli_success(self):
        """Test successfully adding a task through the CLI."""
        task_manager = TaskManager()
        
        # Simulate user input for title and empty description
        user_inputs = ["New Task", ""]  # title, then empty description
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                add_task_ui(task_manager)
        
        # Verify the task was added
        assert len(task_manager.list_tasks()) == 1
        task = task_manager.list_tasks()[0]
        assert task.title == "New Task"
        assert task.description is None
        assert task.completed is False
        
        # Verify success message was printed
        output = captured_output.getvalue()
        assert "Task added successfully" in output
    
    def test_add_task_cli_with_description(self):
        """Test adding a task with description through the CLI."""
        task_manager = TaskManager()
        
        # Simulate user input for title and description
        user_inputs = ["New Task", "A detailed description"]  # title, then description
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                add_task_ui(task_manager)
        
        # Verify the task was added with description
        assert len(task_manager.list_tasks()) == 1
        task = task_manager.list_tasks()[0]
        assert task.title == "New Task"
        assert task.description == "A detailed description"
        assert task.completed is False
    
    def test_add_task_cli_empty_title_error(self):
        """Test error handling when adding a task with empty title."""
        task_manager = TaskManager()
        
        # Simulate user input for empty title
        user_inputs = ["", ""]  # empty title, then empty description
        input_generator = iter(user_inputs)
        
        with patch('builtins.input', lambda _: next(input_generator)):
            # Capture print output
            captured_output = io.StringIO()
            with patch('sys.stdout', captured_output):
                add_task_ui(task_manager)
        
        # Verify no task was added
        assert len(task_manager.list_tasks()) == 0
        
        # Verify error message was printed
        output = captured_output.getvalue()
        assert "Error: Task title is required" in output