"""Flask application factory with blueprint registration."""

from flask import Flask, jsonify, redirect
from flasgger import Flasgger
from config import get_config
from routes import tasks_bp


def create_app(config_name: str = None) -> Flask:
    """Create and configure Flask application.
    
    Args:
        config_name (str, optional): Configuration name (development, testing, production).
                                     Defaults to FLASK_ENV environment variable.
    
    Returns:
        Flask: Configured Flask application instance.
    """
    app = Flask(__name__)
    
    # Load configuration
    config_class = get_config(config_name)
    app.config.from_object(config_class)
    
    # Register blueprints
    app.register_blueprint(tasks_bp)
    
    # Setup Swagger/Flasgger with minimal config
    Flasgger(app)
    
    # Register error handlers
    _register_error_handlers(app)
    
    # Add documentation redirect
    @app.route("/api/docs")
    def api_docs_redirect():
        """Redirect to Swagger UI documentation."""
        return redirect("/apidocs")
    
    # Health check endpoint
    @app.route("/api/v1/health", methods=["GET"])
    def health_check():
        """Health check endpoint.
        
        ---
        get:
          summary: Health check
          description: Check if the API is running
          tags:
            - Health
          responses:
            200:
              description: API is healthy
        """
        return jsonify({"status": "healthy"}), 200
    
    return app


def _register_error_handlers(app: Flask) -> None:
    """Register error handlers for the application.
    
    Args:
        app (Flask): Flask application instance.
    """
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return jsonify({"error": "Resource not found"}), 404
    
    @app.errorhandler(405)
    def method_not_allowed(error):
        """Handle 405 errors."""
        return jsonify({"error": "Method not allowed"}), 405
    
    @app.errorhandler(400)
    def bad_request(error):
        """Handle 400 errors."""
        return jsonify({"error": "Bad request"}), 400
    
    @app.errorhandler(500)
    def internal_server_error(error):
        """Handle 500 errors."""
        return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    app = create_app()
    app.run(debug=app.config.get("DEBUG", False))
