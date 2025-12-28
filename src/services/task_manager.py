"""
Task Manager service for the Todo application.

This module provides the core business logic for managing tasks,
including creating, reading, updating, and deleting tasks.
"""
from typing import List, Optional
from src.models.task import Task


class TaskManager:
    """
    Service class that manages all task-related operations.

    The TaskManager handles all CRUD operations for tasks and maintains
    the in-memory storage of tasks for the application.
    """

    def __init__(self):
        """
        Initialize a new TaskManager instance.

        Sets up the in-memory storage for tasks and the ID counter.
        """
        self._tasks: dict[int, Task] = {}  # Changed from List to dict for O(1) lookup
        self._next_id = 1

    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Create a new task with a unique ID.

        Args:
            title (str): The title of the task (required)
            description (str, optional): The description of the task

        Returns:
            Task: The newly created Task instance

        Raises:
            ValueError: If the title is empty
        """
        # Create task with auto-generated ID and mark as incomplete by default
        task_id = self._get_next_id()
        task = Task(
            task_id=task_id,
            title=title,
            description=description,
            completed=False
        )
        self._tasks[task_id] = task  # Store in dictionary using ID as key
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID, or None if not found
        """
        return self._tasks.get(task_id)  # O(1) lookup in dictionary

    def list_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List[Task]: A list of all tasks
        """
        return list(self._tasks.values())  # Return all task objects as a list

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's title and/or description.
        
        Args:
            task_id (int): The ID of the task to update
            title (str, optional): The new title for the task
            description (str, optional): The new description for the task
            
        Returns:
            Task: The updated Task instance, or None if task not found
        """
        task = self.get_task(task_id)
        if task is None:
            return None

        if title is not None:
            task.title = title.strip() if title.strip() else task.title
        if description is not None:
            task.description = description.strip() if description else None

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Task: The updated Task instance, or None if task not found
        """
        task = self._tasks.get(task_id)
        if task is None:
            return None

        task.completed = not task.completed
        return task

    def _get_next_id(self) -> int:
        """
        Generate and return the next available task ID.
        
        Returns:
            int: The next available task ID
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id