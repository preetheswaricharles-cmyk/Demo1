"""Pytest fixtures and configuration for testing."""

import pytest
import tempfile
import os
from app import create_app
from repositories.task_repository import TaskRepository


@pytest.fixture
def app():
    """Create application for testing.
    
    Yields:
        Flask: Flask application in testing mode.
    """
    app = create_app("testing")
    
    with app.app_context():
        yield app


@pytest.fixture
def client(app):
    """Create test client.
    
    Args:
        app: Flask application fixture.
    
    Returns:
        FlaskClient: Test client.
    """
    return app.test_client()


@pytest.fixture
def repository():
    """Create temporary SQLite repository for testing.
    
    Yields:
        TaskRepository: Repository instance with temporary database file.
    """
    # Create a temporary database file
    fd, temp_db_path = tempfile.mkstemp(suffix=".db", prefix="test_")
    os.close(fd)
    
    repo = TaskRepository(database_url=f"sqlite:///{temp_db_path}")
    yield repo
    
    # Cleanup
    try:
        os.unlink(temp_db_path)
    except OSError:
        pass

