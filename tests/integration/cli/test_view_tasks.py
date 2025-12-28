"""
Integration tests for the view tasks CLI flow.

This module tests the integration between the CLI interface and
the TaskManager service when viewing tasks.
"""
import io
import sys
from unittest.mock import patch
from src.services.task_manager import TaskManager
from src.cli.main import view_tasks_ui


class TestViewTasksCLI:
    """Test cases for the view tasks CLI flow."""
    
    def test_view_tasks_cli_no_tasks_message(self):
        """Test that appropriate message is shown when no tasks exist."""
        task_manager = TaskManager()
        
        # Capture print output
        captured_output = io.StringIO()
        with patch('sys.stdout', captured_output):
            view_tasks_ui(task_manager)
        
        output = captured_output.getvalue()
        assert "No tasks available" in output
    
    def test_view_tasks_cli_single_task(self):
        """Test viewing a single task through the CLI."""
        task_manager = TaskManager()
        task_manager.create_task("Test Task", "A description")
        
        # Capture print output
        captured_output = io.StringIO()
        with patch('sys.stdout', captured_output):
            view_tasks_ui(task_manager)
        
        output = captured_output.getvalue()
        assert "Test Task" in output
        assert "A description" in output
        assert "○ [1]" in output  # Incomplete task marker
    
    def test_view_tasks_cli_multiple_tasks(self):
        """Test viewing multiple tasks through the CLI."""
        task_manager = TaskManager()
        task_manager.create_task("First Task", "Description 1")
        task_manager.create_task("Second Task")  # No description
        task3 = task_manager.create_task("Third Task", "Description 3")
        
        # Mark the third task as complete
        task_manager.toggle_completion(task3.id)
        
        # Capture print output
        captured_output = io.StringIO()
        with patch('sys.stdout', captured_output):
            view_tasks_ui(task_manager)
        
        output = captured_output.getvalue()
        
        # Check that all tasks appear in the output
        assert "First Task" in output
        assert "Second Task" in output
        assert "Third Task" in output
        assert "Description 1" in output
        assert "Description 3" in output
        
        # Check completion status markers
        assert "○ [1]" in output  # Incomplete
        assert "○ [2]" in output  # Incomplete
        assert "✓ [3]" in output  # Complete
    
    def test_view_tasks_cli_after_task_operations(self):
        """Test viewing tasks after various operations."""
        task_manager = TaskManager()
        
        # Create tasks
        task_manager.create_task("Task 1")
        task_manager.create_task("Task 2", "Description for task 2")
        
        # Update a task
        task_manager.update_task(1, "Updated Task 1")
        
        # Mark a task as complete
        task_manager.toggle_completion(2)
        
        # Capture print output
        captured_output = io.StringIO()
        with patch('sys.stdout', captured_output):
            view_tasks_ui(task_manager)
        
        output = captured_output.getvalue()

        # Check updated task
        assert "Updated Task 1" in output

        # Check completed task
        assert "✓ [2]" in output  # Task 2 should be marked as complete