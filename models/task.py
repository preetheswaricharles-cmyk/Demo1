"""Task model."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional, Literal


@dataclass
class Task:
    """Task dataclass.
    
    Attributes:
        id (Optional[int]): Unique task identifier.
        title (str): Task title.
        description (str): Task description.
        status (Literal["todo", "in_progress", "done"]): Task status.
        priority (Literal[1, 2, 3]): Task priority (1=low, 2=medium, 3=high).
        created_at (datetime): Task creation timestamp.
    """
    
    title: str
    description: str
    status: Literal["todo", "in_progress", "done"] = "todo"
    priority: Literal[1, 2, 3] = 2
    id: Optional[int] = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    
    def to_dict(self) -> dict:
        """Convert task to dictionary.
        
        Returns:
            dict: Task as dictionary.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """Create task from dictionary.
        
        Args:
            data (dict): Dictionary containing task data.
        
        Returns:
            Task: Task instance.
        """
        return cls(
            id=data.get("id"),
            title=data.get("title"),
            description=data.get("description"),
            status=data.get("status", "todo"),
            priority=data.get("priority", 2),
            created_at=data.get("created_at", datetime.now(timezone.utc)),
        )
