"""Task routes - CRUD endpoints for tasks."""

from flask import Blueprint, request, jsonify
from werkzeug.exceptions import BadRequest
from services.task_service import TaskService
from repositories.task_repository import TaskRepository
from validators.task_validator import TaskValidator

# Create blueprint
tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/v1/tasks")

# Initialize repository and service
repository = TaskRepository()
service = TaskService(repository)


@tasks_bp.route("", methods=["POST"])
def create_task():
    """Create a new task.
    
    ---
    post:
      summary: Create a new task
      description: Create a new task with the provided details
      tags:
        - Tasks
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - title
                - description
              properties:
                title:
                  type: string
                  description: Task title (1-255 characters)
                  example: "Complete project"
                description:
                  type: string
                  description: Task description (0-2000 characters)
                  example: "Finish the Flask API project"
                status:
                  type: string
                  enum: ["todo", "in_progress", "done"]
                  description: Task status
                  default: "todo"
                priority:
                  type: integer
                  enum: [1, 2, 3]
                  description: Task priority (1=low, 2=medium, 3=high)
                  default: 2
      responses:
        201:
          description: Task created successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: integer
                    example: 1
                  title:
                    type: string
                    example: "Complete project"
                  description:
                    type: string
                    example: "Finish the Flask API project"
                  status:
                    type: string
                    example: "todo"
                  priority:
                    type: integer
                    example: 2
                  created_at:
                    type: string
                    format: date-time
        400:
          description: Invalid request data
        500:
          description: Server error
    """
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Request body is required"}), 400
        
        task = service.create_task(data)
        return jsonify(task.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


@tasks_bp.route("", methods=["GET"])
def get_tasks():
    """Get all tasks.
    
    ---
    get:
      summary: Get all tasks
      description: Retrieve all tasks from the database
      tags:
        - Tasks
      parameters:
        - name: status
          in: query
          description: Filter tasks by status
          schema:
            type: string
            enum: ["todo", "in_progress", "done"]
      responses:
        200:
          description: List of tasks
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    id:
                      type: integer
                    title:
                      type: string
                    description:
                      type: string
                    status:
                      type: string
                    priority:
                      type: integer
                    created_at:
                      type: string
                      format: date-time
        500:
          description: Server error
    """
    try:
        status = request.args.get("status")
        
        if status:
            tasks = service.get_tasks_by_status(status)
        else:
            tasks = service.get_all_tasks()
        
        return jsonify([task.to_dict() for task in tasks]), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


@tasks_bp.route("/<int:task_id>", methods=["GET"])
def get_task(task_id: int):
    """Get a task by ID.
    
    ---
    get:
      summary: Get a task by ID
      description: Retrieve a specific task using its ID
      tags:
        - Tasks
      parameters:
        - name: task_id
          in: path
          required: true
          description: Task ID
          schema:
            type: integer
      responses:
        200:
          description: Task found
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: integer
                  title:
                    type: string
                  description:
                    type: string
                  status:
                    type: string
                  priority:
                    type: integer
                  created_at:
                    type: string
                    format: date-time
        404:
          description: Task not found
        500:
          description: Server error
    """
    try:
        task = service.get_task(task_id)
        
        if not task:
            return jsonify({"error": "Task not found"}), 404
        
        return jsonify(task.to_dict()), 200
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


@tasks_bp.route("/<int:task_id>", methods=["PUT"])
def update_task(task_id: int):
    """Update a task.
    
    ---
    put:
      summary: Update a task
      description: Update one or more fields of a task
      tags:
        - Tasks
      parameters:
        - name: task_id
          in: path
          required: true
          description: Task ID
          schema:
            type: integer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                title:
                  type: string
                  description: Task title
                  example: "Updated title"
                description:
                  type: string
                  description: Task description
                  example: "Updated description"
                status:
                  type: string
                  enum: ["todo", "in_progress", "done"]
                  description: Task status
                priority:
                  type: integer
                  enum: [1, 2, 3]
                  description: Task priority
      responses:
        200:
          description: Task updated successfully
          content:
            application/json:
              schema:
                type: object
        404:
          description: Task not found
        400:
          description: Invalid request data
        500:
          description: Server error
    """
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Request body is required"}), 400
        
        task = service.update_task(task_id, data)
        
        if not task:
            return jsonify({"error": "Task not found"}), 404
        
        return jsonify(task.to_dict()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
def delete_task(task_id: int):
    """Delete a task.
    
    ---
    delete:
      summary: Delete a task
      description: Delete a specific task using its ID
      tags:
        - Tasks
      parameters:
        - name: task_id
          in: path
          required: true
          description: Task ID
          schema:
            type: integer
      responses:
        204:
          description: Task deleted successfully
        404:
          description: Task not found
        500:
          description: Server error
    """
    try:
        deleted = service.delete_task(task_id)
        
        if not deleted:
            return jsonify({"error": "Task not found"}), 404
        
        return "", 204
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500


@tasks_bp.route("/status/<status_value>", methods=["GET"])
def get_tasks_by_status(status_value: str):
    """Get tasks by status.
    
    ---
    get:
      summary: Get tasks by status
      description: Retrieve all tasks with a specific status
      tags:
        - Tasks
      parameters:
        - name: status_value
          in: path
          required: true
          description: Task status
          schema:
            type: string
            enum: ["todo", "in_progress", "done"]
      responses:
        200:
          description: List of tasks with the specified status
          content:
            application/json:
              schema:
                type: array
        400:
          description: Invalid status
        500:
          description: Server error
    """
    try:
        tasks = service.get_tasks_by_status(status_value)
        return jsonify([task.to_dict() for task in tasks]), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500
