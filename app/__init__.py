import os
from flask import Flask
from flask_swagger_ui import get_swaggerui_blueprint


def create_app(test_config=None):
    app = Flask(__name__)

    SWAGGER_URL = "/swagger"
    API_URL = "/static/swagger.json"

    swaggerui_blueprint = get_swaggerui_blueprint(
        SWAGGER_URL,
        API_URL,
        config={
            "app_name": "Task Tracker API"
        }
    )

    app.register_blueprint(
        swaggerui_blueprint,
        url_prefix=SWAGGER_URL
    )

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "development-secret-key"
    )

    app.config["DATABASE"] = os.path.abspath(
        os.path.join(app.root_path, "..", "task_tracker.db")
    )

    # Apply test settings before initializing the database
    if test_config:
        app.config.update(test_config)

    from app.database import init_db

    with app.app_context():
        init_db()

    from app.routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp)

    from app.routes.task_routes import task_bp
    app.register_blueprint(task_bp)

    return app