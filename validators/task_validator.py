"""Task validator."""

from typing import Any, Literal


class TaskValidator:
    """Validator class for task data."""
    
    MIN_TITLE_LENGTH = 1
    MAX_TITLE_LENGTH = 255
    MIN_DESCRIPTION_LENGTH = 0
    MAX_DESCRIPTION_LENGTH = 2000
    VALID_STATUSES = {"todo", "in_progress", "done"}
    VALID_PRIORITIES = {1, 2, 3}
    
    @classmethod
    def validate_create(cls, data: dict) -> dict:
        """Validate task creation data.
        
        Args:
            data (dict): Task data to validate.
        
        Returns:
            dict: Validated data.
        
        Raises:
            ValueError: If validation fails.
        """
        if not isinstance(data, dict):
            raise ValueError("Request body must be a dictionary")
        
        # Validate title
        title = data.get("title", "").strip()
        if not title:
            raise ValueError("Title is required and cannot be empty")
        if len(title) < cls.MIN_TITLE_LENGTH or len(title) > cls.MAX_TITLE_LENGTH:
            raise ValueError(
                f"Title must be between {cls.MIN_TITLE_LENGTH} "
                f"and {cls.MAX_TITLE_LENGTH} characters"
            )
        
        # Validate description
        description = data.get("description", "").strip()
        if len(description) < cls.MIN_DESCRIPTION_LENGTH or \
           len(description) > cls.MAX_DESCRIPTION_LENGTH:
            raise ValueError(
                f"Description must be between {cls.MIN_DESCRIPTION_LENGTH} "
                f"and {cls.MAX_DESCRIPTION_LENGTH} characters"
            )
        
        # Validate status (optional)
        status = data.get("status", "todo")
        if status not in cls.VALID_STATUSES:
            raise ValueError(
                f"Status must be one of {cls.VALID_STATUSES}"
            )
        
        # Validate priority (optional)
        priority = data.get("priority", 2)
        if priority not in cls.VALID_PRIORITIES:
            raise ValueError(
                f"Priority must be one of {cls.VALID_PRIORITIES}"
            )
        
        return {
            "title": title,
            "description": description,
            "status": status,
            "priority": priority,
        }
    
    @classmethod
    def validate_update(cls, data: dict) -> dict:
        """Validate task update data.
        
        Args:
            data (dict): Task data to validate.
        
        Returns:
            dict: Validated data.
        
        Raises:
            ValueError: If validation fails.
        """
        if not isinstance(data, dict):
            raise ValueError("Request body must be a dictionary")
        
        validated = {}
        
        # Validate title if provided
        if "title" in data:
            title = data.get("title", "").strip()
            if not title:
                raise ValueError("Title cannot be empty")
            if len(title) < cls.MIN_TITLE_LENGTH or len(title) > cls.MAX_TITLE_LENGTH:
                raise ValueError(
                    f"Title must be between {cls.MIN_TITLE_LENGTH} "
                    f"and {cls.MAX_TITLE_LENGTH} characters"
                )
            validated["title"] = title
        
        # Validate description if provided
        if "description" in data:
            description = data.get("description", "").strip()
            if len(description) < cls.MIN_DESCRIPTION_LENGTH or \
               len(description) > cls.MAX_DESCRIPTION_LENGTH:
                raise ValueError(
                    f"Description must be between {cls.MIN_DESCRIPTION_LENGTH} "
                    f"and {cls.MAX_DESCRIPTION_LENGTH} characters"
                )
            validated["description"] = description
        
        # Validate status if provided
        if "status" in data:
            status = data.get("status")
            if status not in cls.VALID_STATUSES:
                raise ValueError(
                    f"Status must be one of {cls.VALID_STATUSES}"
                )
            validated["status"] = status
        
        # Validate priority if provided
        if "priority" in data:
            priority = data.get("priority")
            if priority not in cls.VALID_PRIORITIES:
                raise ValueError(
                    f"Priority must be one of {cls.VALID_PRIORITIES}"
                )
            validated["priority"] = priority
        
        if not validated:
            raise ValueError("At least one field must be provided for update")
        
        return validated
    
    @classmethod
    def validate_task_id(cls, task_id: Any) -> int:
        """Validate task ID.
        
        Args:
            task_id (Any): Task ID to validate.
        
        Returns:
            int: Validated task ID.
        
        Raises:
            ValueError: If validation fails.
        """
        try:
            task_id_int = int(task_id)
            if task_id_int <= 0:
                raise ValueError("Task ID must be a positive integer")
            return task_id_int
        except (TypeError, ValueError) as e:
            raise ValueError(f"Invalid task ID: {str(e)}")
