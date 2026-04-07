"""Task service - business logic layer."""

from typing import List, Optional
from models.task import Task
from repositories.task_repository import TaskRepository
from validators.task_validator import TaskValidator


class TaskService:
    """Service class for task business logic.
    
    This class handles the business logic for task management, acting as an
    intermediary between the routes and the repository layer.
    """
    
    def __init__(self, repository: TaskRepository):
        """Initialize the service.
        
        Args:
            repository (TaskRepository): Task repository instance.
        """
        self.repository = repository
        self.validator = TaskValidator
    
    def create_task(self, data: dict) -> Task:
        """Create a new task.
        
        Args:
            data (dict): Task data to create.
        
        Returns:
            Task: Created task.
        
        Raises:
            ValueError: If validation fails.
        """
        validated_data = self.validator.validate_create(data)
        
        task = Task(
            title=validated_data["title"],
            description=validated_data["description"],
            status=validated_data["status"],
            priority=validated_data["priority"],
        )
        
        return self.repository.create(task)
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID.
        
        Args:
            task_id (int): Task ID.
        
        Returns:
            Optional[Task]: Task if found, None otherwise.
        """
        return self.repository.get_by_id(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks.
        
        Returns:
            List[Task]: List of all tasks.
        """
        return self.repository.get_all()
    
    def get_tasks_by_status(self, status: str) -> List[Task]:
        """Get tasks by status.
        
        Args:
            status (str): Task status.
        
        Returns:
            List[Task]: List of tasks with given status.
        """
        if status not in self.validator.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.validator.VALID_STATUSES}")
        
        return self.repository.get_by_status(status)
    
    def update_task(self, task_id: int, data: dict) -> Optional[Task]:
        """Update a task.
        
        Args:
            task_id (int): Task ID.
            data (dict): Task data to update.
        
        Returns:
            Optional[Task]: Updated task if found, None otherwise.
        
        Raises:
            ValueError: If validation fails.
        """
        validated_data = self.validator.validate_update(data)
        
        return self.repository.update(task_id, validated_data)
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task.
        
        Args:
            task_id (int): Task ID.
        
        Returns:
            bool: True if task was deleted, False if not found.
        """
        return self.repository.delete(task_id)
