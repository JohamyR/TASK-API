from flask import Flask
from config import Config
from src.database.db_postgres import init_db

from src.routes.AuthRoutes import auth_bp
from src.routes.TaskRoutes import task_bp

# Importar modelos para que Flask-Migrate los detecte
from src.models.UserModel import User
from src.models.TaskModel import Task

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    init_db(app)

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(task_bp, url_prefix="/api/tasks")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)