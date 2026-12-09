
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from sqlalchemy import event
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()


def enable_foreign_keys(connection, record):
    cursor = connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


@login_manager.user_loader
def load_user(user_id):
    from app.models import User

    try:
        user = db.session.get(User, int(user_id))
        if user and user.is_active:
            return user
    except (ValueError, TypeError):
        pass

    return None


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config is not None:
        app.config.update(test_config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "main.login"
    csrf.init_app(app)

    login_manager.login_message = "Please log in to continue."
    login_manager.login_message_category = "warning"

    from app import models
    from app.routes import main

    app.register_blueprint(main)

    with app.app_context():
        event.listen(db.engine, "connect", enable_foreign_keys)
        db.create_all()

    return app
