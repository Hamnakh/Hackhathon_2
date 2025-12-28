"""
Task model for the Todo application.

This module defines the Task entity with its attributes and validation rules.
"""
from typing import Optional


class Task:
    """
    Represents a single task in the Todo application.

    Attributes:
        id (int): Unique identifier for the task
        title (str): The main description of the task (required)
        description (str): Additional details about the task (optional)
        completed (bool): Indicates if the task is completed or pending
    """
    
    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): The main description of the task
            description (str, optional): Additional details about the task
            completed (bool): Whether the task is completed (default: False)
        
        Raises:
            ValueError: If title is empty or task_id is not an integer
        """
        if not title or not title.strip():
            raise ValueError("Title must be provided and cannot be empty")
        
        if not isinstance(task_id, int):
            raise ValueError("Task ID must be an integer")
        
        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else None
        self.completed = completed

    def __str__(self) -> str:
        """
        Return a string representation of the task.
        
        Returns:
            str: Formatted string representation of the task
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"[{self.id}] {self.title} - {status}"

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.
        
        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }

    @classmethod
    def from_dict(cls, data: dict):
        """
        Create a Task instance from a dictionary.
        
        Args:
            data (dict): Dictionary containing task data
            
        Returns:
            Task: New Task instance created from the dictionary
        """
        return cls(
            task_id=data['id'],
            title=data['title'],
            description=data.get('description'),
            completed=data.get('completed', False)
        )