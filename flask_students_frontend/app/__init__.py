from flask import Flask
from .config import Config
import os

def create_app():
    # Ruta base = carpeta donde está este archivo (__init__.py)
    base_dir = os.path.abspath(os.path.dirname(__file__))

    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "..", "templates"),
        static_folder=os.path.join(base_dir, "..", "static"),
    )

    app.config.from_object(Config)

    from .routes import frontend_bp
    app.register_blueprint(frontend_bp)

    return app
