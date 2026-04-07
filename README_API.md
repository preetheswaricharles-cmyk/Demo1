# Task Management REST API

A complete Flask REST API for managing tasks with CRUD operations, featuring Swagger API documentation and SQLite database persistence.

## Features

- **Complete CRUD Operations**: Create, read, update, and delete tasks
- **Task Management**: Organize tasks with status (todo, in_progress, done) and priority (1-3)
- **Swagger API Documentation**: Interactive API documentation and testing
- **SQLite Database**: Lightweight persistence with parameterised queries
- **Input Validation**: Comprehensive validation layer for all inputs
- **Type Hints**: Full Python type hints throughout the codebase
- **Unit Tests**: Comprehensive pytest suite with fixtures
- **Configuration Management**: Environment-based configuration using python-dotenv
- **Clean Architecture**: Separated layers (routes, services, repositories)

## Project Structure

```
.
├── app.py                      # Flask application factory with Swagger setup
├── config.py                   # Configuration management
├── requirements.txt            # Project dependencies
├── .env.example               # Example environment variables
├── .copilotignore             # Files to ignore from Copilot
│
├── models/
│   ├── __init__.py
│   └── task.py               # Task dataclass model
│
├── validators/
│   ├── __init__.py
│   └── task_validator.py     # Task input validation
│
├── repositories/
│   ├── __init__.py
│   └── task_repository.py    # Data access layer (SQLite)
│
├── services/
│   ├── __init__.py
│   └── task_service.py       # Business logic layer
│
├── routes/
│   ├── __init__.py
│   └── task_routes.py        # API endpoints (CRUD)
│
└── tests/
    ├── conftest.py           # Pytest fixtures
    └── test_task_service.py  # Unit tests
```

## Setup Instructions

### 1. Clone or Download the Project

```bash
cd your-project-directory
```

### 2. Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your settings (optional for development)
```

### 5. Run the Application

```bash
# Development mode with flask command
flask run

# Or using Python
python app.py
```

The API will be available at `http://localhost:5000`

### 6. Access Swagger Documentation

Navigate to `http://localhost:5000/api/docs` to view interactive API documentation.

## API Endpoints

### Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/health` | Check API health status |

### Task Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/tasks` | Create a new task |
| GET | `/api/v1/tasks` | Get all tasks (supports `?status=` filter) |
| GET | `/api/v1/tasks/<id>` | Get a specific task |
| PUT | `/api/v1/tasks/<id>` | Update a task |
| DELETE | `/api/v1/tasks/<id>` | Delete a task |
| GET | `/api/v1/tasks/status/<status>` | Get tasks by status |

## API Examples

### Create a Task

```bash
curl -X POST http://localhost:5000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project",
    "description": "Finish the Flask API project",
    "status": "todo",
    "priority": 3
  }'
```

**Response (201 Created):**
```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the Flask API project",
  "status": "todo",
  "priority": 3,
  "created_at": "2024-01-15T10:30:00"
}
```

### Get All Tasks

```bash
curl http://localhost:5000/api/v1/tasks
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Complete project",
    "description": "Finish the Flask API project",
    "status": "todo",
    "priority": 3,
    "created_at": "2024-01-15T10:30:00"
  }
]
```

### Get Tasks by Status

```bash
curl "http://localhost:5000/api/v1/tasks?status=todo"
```

### Get a Specific Task

```bash
curl http://localhost:5000/api/v1/tasks/1
```

### Update a Task

```bash
curl -X PUT http://localhost:5000/api/v1/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "in_progress"
  }'
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the Flask API project",
  "status": "in_progress",
  "priority": 3,
  "created_at": "2024-01-15T10:30:00"
}
```

### Delete a Task

```bash
curl -X DELETE http://localhost:5000/api/v1/tasks/1
```

**Response (204 No Content)**

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=. --cov-report=html
```

## Task Model

```python
@dataclass
class Task:
    id: Optional[int]                                    # Auto-generated ID
    title: str                                           # 1-255 characters
    description: str                                     # 0-2000 characters
    status: Literal["todo", "in_progress", "done"]       # Task status
    priority: Literal[1, 2, 3]                          # 1=low, 2=medium, 3=high
    created_at: datetime                                 # Creation timestamp
```

## Configuration

### Environment Variables

- `FLASK_ENV`: Flask environment (development, testing, production)
- `FLASK_APP`: Flask application module (app.py)
- `DEBUG`: Debug mode (True/False)
- `DATABASE_URL`: SQLite database URL (default: sqlite:///tasks.db)
- `API_TITLE`: API title for Swagger
- `API_VERSION`: API version
- `API_DESCRIPTION`: API description
- `SWAGGER_ENABLED`: Enable/disable Swagger UI (True/False)

## Architecture

### Layers

1. **Routes Layer** (`routes/`)
   - HTTP endpoints
   - Request/response handling
   - Swagger documentation

2. **Services Layer** (`services/`)
   - Business logic
   - Validation orchestration
   - Use case implementation

3. **Validators Layer** (`validators/`)
   - Input validation
   - Data sanitization
   - Business rule validation

4. **Repositories Layer** (`repositories/`)
   - Data access
   - Query execution
   - Database schema management

5. **Models Layer** (`models/`)
   - Data structures
   - Domain objects

## Security Features

- **Parameterised Queries**: All SQL queries use parameterised statements to prevent SQL injection
- **Input Validation**: Comprehensive validation of all user inputs
- **Error Handling**: Proper error messages without exposing sensitive information
- **.copilotignore**: Prevents sensitive files from being exposed to AI assistants

## Development

### Adding New Features

1. Create validator methods in `validators/task_validator.py`
2. Implement repository methods in `repositories/task_repository.py`
3. Add service methods in `services/task_service.py`
4. Create route handlers in `routes/task_routes.py`
5. Add unit tests in `tests/`

### Code Standards

- **Type Hints**: Use Python type hints throughout
- **Docstrings**: Google-style docstrings for all functions
- **PEP 8**: Follow PEP 8 naming conventions
- **SQL**: Use parameterised queries only

## Dependencies

See `requirements.txt` for a complete list of dependencies.

Key dependencies:
- Flask
- Flask-Swagger-UI
- python-dotenv
- pytest
- pytest-cov

## Database

The application uses SQLite with the following schema:

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'todo',
    priority INTEGER NOT NULL DEFAULT 2,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
)
```

## Troubleshooting

### Port Already in Use

If port 5000 is already in use, you can specify a different port:

```bash
flask run --port 5001
```

### Database Issues

To reset the database, delete `tasks.db` and restart the application.

### Import Errors

Ensure all packages are installed:

```bash
pip install -r requirements.txt
```

## License

This project is provided as-is for educational and development purposes.

## Contributing

Feel free to extend this API by:

1. Adding authentication
2. Implementing pagination
3. Adding filtering options
4. Creating database migrations
5. Adding caching
6. Implementing task categories or tags
