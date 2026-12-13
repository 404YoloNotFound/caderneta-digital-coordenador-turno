import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Configuracoes base da aplicacao Flask."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-caderneta-digital")
    DATABASE_PATH = os.path.join(BASE_DIR, "instance", "caderneta.db")
    DEBUG = True
