"""
Unit tests for the Task model.

This module tests the Task class to ensure it properly validates
and handles task data as specified in the requirements.
"""
import pytest
from src.models.task import Task


class TestTaskModel:
    """Test cases for the Task model."""
    
    def test_create_task_with_required_fields(self):
        """Test creating a task with required fields."""
        task = Task(task_id=1, title="Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description is None
        assert task.completed is False
    
    def test_create_task_with_optional_description(self):
        """Test creating a task with optional description."""
        task = Task(task_id=1, title="Test Task", description="A sample task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "A sample task"
        assert task.completed is False
    
    def test_create_task_as_completed(self):
        """Test creating a task with completed status."""
        task = Task(task_id=1, title="Test Task", completed=True)
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.completed is True
    
    def test_task_title_required_validation(self):
        """Test that creating a task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must be provided and cannot be empty"):
            Task(task_id=1, title="")
        
        with pytest.raises(ValueError, match="Title must be provided and cannot be empty"):
            Task(task_id=1, title="   ")  # Only whitespace
    
    def test_task_id_must_be_integer(self):
        """Test that creating a task with non-integer ID raises ValueError."""
        with pytest.raises(ValueError, match="Task ID must be an integer"):
            Task(task_id="invalid", title="Test Task")
        
        with pytest.raises(ValueError, match="Task ID must be an integer"):
            Task(task_id=1.5, title="Test Task")
    
    def test_task_string_representation(self):
        """Test the string representation of a task."""
        task = Task(task_id=1, title="Test Task", completed=False)
        assert str(task) == "[1] Test Task - Incomplete"
        
        task.completed = True
        assert str(task) == "[1] Test Task - Complete"
    
    def test_task_to_dict(self):
        """Test converting a task to dictionary."""
        task = Task(task_id=1, title="Test Task", description="A description", completed=True)
        expected_dict = {
            'id': 1,
            'title': 'Test Task',
            'description': 'A description',
            'completed': True
        }
        
        assert task.to_dict() == expected_dict
    
    def test_task_from_dict(self):
        """Test creating a task from dictionary."""
        data = {
            'id': 1,
            'title': 'Test Task',
            'description': 'A description',
            'completed': True
        }

        task = Task.from_dict(data)
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "A description"
        assert task.completed is True

    def test_task_title_with_whitespace_only_fails(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Title must be provided and cannot be empty"):
            Task(task_id=1, title="   ")

    def test_task_title_with_newlines_and_spaces_fails(self):
        """Test that creating a task with only newlines and spaces fails."""
        with pytest.raises(ValueError, match="Title must be provided and cannot be empty"):
            Task(task_id=1, title="\n\t  \t\n")

    def test_task_description_with_only_whitespace_strips_properly(self):
        """Test that description with only whitespace gets properly handled."""
        task = Task(task_id=1, title="Test Task", description="   ")
        assert task.description == ""  # Should be stripped to empty string

    def test_task_description_with_mixed_content_strips_properly(self):
        """Test that description with leading/trailing whitespace gets stripped."""
        task = Task(task_id=1, title="Test Task", description="  description with spaces  ")
        assert task.description == "description with spaces"

    def test_task_id_zero_is_valid(self):
        """Test that task ID of zero is valid."""
        task = Task(task_id=0, title="Test Task")
        assert task.id == 0
        assert task.title == "Test Task"

    def test_task_id_negative_is_valid(self):
        """Test that negative task IDs are valid."""
        task = Task(task_id=-1, title="Test Task")
        assert task.id == -1
        assert task.title == "Test Task"