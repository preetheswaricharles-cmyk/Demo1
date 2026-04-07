"""Unit tests for TaskService."""

import pytest
from datetime import datetime
from models.task import Task
from services.task_service import TaskService
from repositories.task_repository import TaskRepository


class TestTaskServiceCreate:
    """Tests for TaskService.create_task method."""
    
    def test_create_task_valid(self, repository):
        """Test creating a valid task.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        data = {
            "title": "Test Task",
            "description": "Test Description",
            "status": "todo",
            "priority": 2,
        }
        
        task = service.create_task(data)
        
        assert task is not None
        assert task.id is not None
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status == "todo"
        assert task.priority == 2
    
    def test_create_task_missing_title(self, repository):
        """Test creating task without title.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        data = {"description": "Test Description"}
        
        with pytest.raises(ValueError):
            service.create_task(data)
    
    def test_create_task_invalid_status(self, repository):
        """Test creating task with invalid status.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        data = {
            "title": "Test Task",
            "description": "Test",
            "status": "invalid_status",
        }
        
        with pytest.raises(ValueError):
            service.create_task(data)
    
    def test_create_task_invalid_priority(self, repository):
        """Test creating task with invalid priority.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        data = {
            "title": "Test Task",
            "description": "Test",
            "priority": 5,
        }
        
        with pytest.raises(ValueError):
            service.create_task(data)


class TestTaskServiceGet:
    """Tests for TaskService get methods."""
    
    def test_get_task_found(self, repository):
        """Test getting existing task.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        # Create a task
        data = {
            "title": "Test Task",
            "description": "Test Description",
        }
        created_task = service.create_task(data)
        
        # Get the task
        retrieved_task = service.get_task(created_task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == created_task.id
        assert retrieved_task.title == "Test Task"
    
    def test_get_task_not_found(self, repository):
        """Test getting non-existent task.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        task = service.get_task(999)
        
        assert task is None
    
    def test_get_all_tasks(self, repository):
        """Test getting all tasks.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        # Create multiple tasks
        data_list = [
            {
                "title": "Task 1",
                "description": "Description 1",
            },
            {
                "title": "Task 2",
                "description": "Description 2",
            },
            {
                "title": "Task 3",
                "description": "Description 3",
            },
        ]
        
        for data in data_list:
            service.create_task(data)
        
        tasks = service.get_all_tasks()
        
        assert len(tasks) == 3
    
    def test_get_tasks_by_status(self, repository):
        """Test getting tasks by status.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        # Create tasks with different statuses
        data_list = [
            {
                "title": "Task 1",
                "description": "Test",
                "status": "todo",
            },
            {
                "title": "Task 2",
                "description": "Test",
                "status": "done",
            },
            {
                "title": "Task 3",
                "description": "Test",
                "status": "todo",
            },
        ]
        
        for data in data_list:
            service.create_task(data)
        
        todo_tasks = service.get_tasks_by_status("todo")
        done_tasks = service.get_tasks_by_status("done")
        
        assert len(todo_tasks) == 2
        assert len(done_tasks) == 1


class TestTaskServiceUpdate:
    """Tests for TaskService.update_task method."""
    
    def test_update_task_valid(self, repository):
        """Test updating a task.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        # Create a task
        data = {
            "title": "Original Title",
            "description": "Original Description",
            "status": "todo",
        }
        created_task = service.create_task(data)
        
        # Update the task
        update_data = {
            "title": "Updated Title",
            "status": "done",
        }
        updated_task = service.update_task(created_task.id, update_data)
        
        assert updated_task is not None
        assert updated_task.title == "Updated Title"
        assert updated_task.status == "done"
        assert updated_task.description == "Original Description"
    
    def test_update_task_invalid_status(self, repository):
        """Test updating task with invalid status.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        # Create a task
        data = {
            "title": "Test Task",
            "description": "Test",
        }
        created_task = service.create_task(data)
        
        # Try to update with invalid status
        update_data = {"status": "invalid_status"}
        
        with pytest.raises(ValueError):
            service.update_task(created_task.id, update_data)
    
    def test_update_non_existent_task(self, repository):
        """Test updating non-existent task.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        update_data = {"title": "New Title"}
        result = service.update_task(999, update_data)
        
        assert result is None


class TestTaskServiceDelete:
    """Tests for TaskService.delete_task method."""
    
    def test_delete_task(self, repository):
        """Test deleting a task.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        # Create a task
        data = {
            "title": "Test Task",
            "description": "Test",
        }
        created_task = service.create_task(data)
        
        # Delete the task
        deleted = service.delete_task(created_task.id)
        
        assert deleted is True
        
        # Verify it's deleted
        retrieved_task = service.get_task(created_task.id)
        assert retrieved_task is None
    
    def test_delete_non_existent_task(self, repository):
        """Test deleting non-existent task.
        
        Args:
            repository: TaskRepository fixture.
        """
        service = TaskService(repository)
        
        deleted = service.delete_task(999)
        
        assert deleted is False
