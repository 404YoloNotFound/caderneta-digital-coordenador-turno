"""Ligacao e inicializacao da base de dados SQLite.

Usa apenas o modulo sqlite3 da biblioteca padrao (sem dependencias novas).

Uso:
    flask --app run init-db      # cria/actualiza as tabelas
    python -m app.database       # equivalente, sem Flask

Dentro de uma rota ou servico:
    from app.database import get_db
    linhas = get_db().execute("SELECT * FROM aluno").fetchall()
"""
import os
import sqlite3

import click
from flask import current_app, g

SCHEMA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")

# PROVISORIO: as medidas oficiais ainda estao por confirmar (docs/requisitos.md, seccao 6).
MEDIDAS_PREDEFINIDAS = [
    "Advertencia verbal",
    "Advertencia escrita",
    "Comunicacao ao encarregado de educacao",
    "Suspensao",
]


def _caminho_por_omissao():
    from config import Config
    return Config.DATABASE_PATH


def get_connection(db_path=None):
    """Abre uma ligacao com chaves estrangeiras activas e linhas acessiveis por nome."""
    db_path = db_path or _caminho_por_omissao()
    pasta = os.path.dirname(db_path)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=None, seed_medidas=True):
    """Cria as tabelas (se nao existirem) e insere as medidas predefinidas."""
    conn = get_connection(db_path)
    try:
        with open(SCHEMA_PATH, encoding="utf-8") as f:
            conn.executescript(f.read())
        if seed_medidas:
            conn.executemany(
                "INSERT OR IGNORE INTO medida (descricao, predefinida) VALUES (?, 1)",
                [(m,) for m in MEDIDAS_PREDEFINIDAS],
            )
        conn.commit()
    finally:
        conn.close()


def get_db():
    """Devolve a ligacao do pedido actual (uma por pedido, fechada no fim)."""
    if "db" not in g:
        g.db = get_connection(current_app.config["DATABASE_PATH"])
    return g.db


def close_db(erro=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_app(app):
    """Regista o fecho da ligacao, o comando 'init-db' e cria a BD se ainda nao existir."""
    app.teardown_appcontext(close_db)

    @app.cli.command("init-db")
    def init_db_command():
        """Cria as tabelas da base de dados SQLite."""
        init_db(app.config["DATABASE_PATH"])
        click.echo("Base de dados inicializada em: " + app.config["DATABASE_PATH"])

    if not os.path.exists(app.config["DATABASE_PATH"]):
        init_db(app.config["DATABASE_PATH"])


if __name__ == "__main__":
    init_db()
    print("Base de dados inicializada em:", _caminho_por_omissao())
