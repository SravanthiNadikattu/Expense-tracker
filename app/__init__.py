from flask import Flask
from app.models import init_db

def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    # 🔴 REQUIRED FOR SESSION (VERY IMPORTANT)
    app.secret_key = "expense-tracker-secret-key"

    init_db()

    from app.routes import main
    app.register_blueprint(main)

    return app