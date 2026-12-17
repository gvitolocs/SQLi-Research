
from flask import Flask

from .routes import bp
from .database import init_db


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "local-research-only"

    app.register_blueprint(bp)

    with app.app_context():
        init_db()

    return app
