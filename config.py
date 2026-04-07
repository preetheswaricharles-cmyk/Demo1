"""Configuration module for the Task Management API.

Loads configuration from environment variables using python-dotenv.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)


class Config:
    """Base configuration class.
    
    Attributes:
        DEBUG (bool): Debug mode flag.
        TESTING (bool): Testing mode flag.
        SQLALCHEMY_DATABASE_URI (str): Database connection string.
        SQLALCHEMY_TRACK_MODIFICATIONS (bool): Track modifications flag.
        JSON_SORT_KEYS (bool): Sort JSON keys in response.
        SWAGGER_ENABLED (bool): Enable Swagger UI.
    """
    
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    TESTING = False
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///tasks.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False
    SWAGGER_ENABLED = os.getenv("SWAGGER_ENABLED", "True").lower() == "true"
    API_TITLE = os.getenv("API_TITLE", "Task Management API")
    API_VERSION = os.getenv("API_VERSION", "1.0.0")
    API_DESCRIPTION = os.getenv(
        "API_DESCRIPTION",
        "REST API for managing tasks with CRUD operations"
    )


class DevelopmentConfig(Config):
    """Development configuration."""
    
    DEBUG = True
    SQLALCHEMY_ECHO = True


class TestingConfig(Config):
    """Testing configuration."""
    
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_ECHO = False


class ProductionConfig(Config):
    """Production configuration."""
    
    DEBUG = False
    SQLALCHEMY_ECHO = False


def get_config(env: str = None) -> type:
    """Get configuration class based on environment.
    
    Args:
        env (str, optional): Environment name (development, testing, production).
                           Defaults to value from FLASK_ENV environment variable.
    
    Returns:
        type: Configuration class.
    """
    if env is None:
        env = os.getenv("FLASK_ENV", "development").lower()
    
    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig,
    }
    
    return config_map.get(env, DevelopmentConfig)
