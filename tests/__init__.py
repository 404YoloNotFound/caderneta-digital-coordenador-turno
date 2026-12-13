import os
from flask import Flask
from config import Config
from app.database import init_app as init_database
from app.routes.main_routes import main_bp


def create_app(config_class=Config):
    """Cria e configura a instancia da aplicacao Flask."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    # Garante que a pasta instance/ existe para a base de dados SQLite (Sprint 4 - Membros 3 e 4)
    os.makedirs(app.instance_path, exist_ok=True)

    # Base de dados SQLite (ligacao por pedido e comando "flask init-db")
    init_database(app)

    # Registo dos blueprints iniciais
    app.register_blueprint(main_bp)

    return app