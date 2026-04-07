"""Task repository - data access layer."""

import sqlite3
from pathlib import Path
from typing import List, Optional
from datetime import datetime
from models.task import Task


class TaskRepository:
    """Repository class for Task data access using SQLite with parameterised queries.
    
    This class handles all database operations for tasks using parameterised SQL
    queries to prevent SQL injection attacks.
    """
    
    def __init__(self, database_url: str = "sqlite:///tasks.db"):
        """Initialize the repository.
        
        Args:
            database_url (str): SQLite database URL.
                               Defaults to "sqlite:///tasks.db".
        """
        # Parse SQLite URL
        if database_url.startswith("sqlite:///"):
            self.db_path = database_url.replace("sqlite:///", "")
        else:
            self.db_path = database_url
        
        self._initialize_database()
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get a database connection.
        
        Returns:
            sqlite3.Connection: Database connection.
        """
        return sqlite3.connect(self.db_path)
    
    def _initialize_database(self) -> None:
        """Initialize the database schema."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Create tasks table with schema
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'todo',
                priority INTEGER NOT NULL DEFAULT 2,
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
    
    def create(self, task: Task) -> Task:
        """Create a new task in the database.
        
        Args:
            task (Task): Task object to create.
        
        Returns:
            Task: Created task with ID populated.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterised query to prevent SQL injection
            cursor.execute(
                """
                INSERT INTO tasks (title, description, status, priority, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    task.title,
                    task.description,
                    task.status,
                    task.priority,
                    task.created_at.isoformat(),
                )
            )
            conn.commit()
            task.id = cursor.lastrowid
            return task
        finally:
            conn.close()
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.
        
        Args:
            task_id (int): Task ID.
        
        Returns:
            Optional[Task]: Task object if found, None otherwise.
        """
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            # Use parameterised query
            cursor.execute(
                "SELECT * FROM tasks WHERE id = ?",
                (task_id,)
            )
            row = cursor.fetchone()
            
            if row:
                return self._row_to_task(row)
            return None
        finally:
            conn.close()
    
    def get_all(self) -> List[Task]:
        """Retrieve all tasks.
        
        Returns:
            List[Task]: List of all tasks.
        """
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
            rows = cursor.fetchall()
            return [self._row_to_task(row) for row in rows]
        finally:
            conn.close()
    
    def update(self, task_id: int, updates: dict) -> Optional[Task]:
        """Update a task.
        
        Args:
            task_id (int): Task ID.
            updates (dict): Dictionary of fields to update.
        
        Returns:
            Optional[Task]: Updated task if found, None otherwise.
        """
        if not updates:
            return self.get_by_id(task_id)
        
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Verify task exists
            cursor.execute("SELECT id FROM tasks WHERE id = ?", (task_id,))
            if not cursor.fetchone():
                return None
            
            # Build parameterised update query
            set_clauses = []
            values = []
            
            for key, value in updates.items():
                set_clauses.append(f"{key} = ?")
                values.append(value)
            
            values.append(task_id)
            
            query = f"UPDATE tasks SET {', '.join(set_clauses)} WHERE id = ?"
            cursor.execute(query, values)
            conn.commit()
            
            return self.get_by_id(task_id)
        finally:
            conn.close()
    
    def delete(self, task_id: int) -> bool:
        """Delete a task.
        
        Args:
            task_id (int): Task ID.
        
        Returns:
            bool: True if task was deleted, False if not found.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterised query
            cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
    
    def get_by_status(self, status: str) -> List[Task]:
        """Retrieve tasks by status.
        
        Args:
            status (str): Task status.
        
        Returns:
            List[Task]: List of tasks with given status.
        """
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            # Use parameterised query
            cursor.execute(
                "SELECT * FROM tasks WHERE status = ? ORDER BY created_at DESC",
                (status,)
            )
            rows = cursor.fetchall()
            return [self._row_to_task(row) for row in rows]
        finally:
            conn.close()
    
    def delete_all(self) -> None:
        """Delete all tasks (useful for testing)."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("DELETE FROM tasks")
            conn.commit()
        except sqlite3.OperationalError:
            # Table doesn't exist, which is fine for testing cleanup
            pass
        finally:
            conn.close()
    
    @staticmethod
    def _row_to_task(row: sqlite3.Row) -> Task:
        """Convert database row to Task object.
        
        Args:
            row (sqlite3.Row): Database row.
        
        Returns:
            Task: Task object.
        """
        created_at_str = row["created_at"]
        created_at = datetime.fromisoformat(created_at_str)
        
        return Task(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            status=row["status"],
            priority=row["priority"],
            created_at=created_at,
        )
