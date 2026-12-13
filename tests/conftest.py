import pytest

from app.database import get_connection, init_db


@pytest.fixture
def db(tmp_path):
    """Base de dados SQLite temporaria, inicializada com o esquema."""
    caminho = str(tmp_path / "teste.db")
    init_db(caminho)
    conn = get_connection(caminho)
    yield conn
    conn.close()


def novo_utilizador(conn, email, perfil):
    return conn.execute(
        "INSERT INTO utilizador (nome, email, palavra_passe, perfil) VALUES ('Teste', ?, 'hash', ?)",
        (email, perfil),
    ).lastrowid


def novo_aluno(conn, matricula):
    return conn.execute(
        "INSERT INTO aluno (nome, numero_matricula) VALUES (?, ?)", ("Aluno " + matricula, matricula)
    ).lastrowid


def nova_queixa(conn, id_professor, estado="PENDENTE", id_avaliador=None, justificacao=None):
    return conn.execute(
        "INSERT INTO queixa (id_professor, data_incidente, descricao, estado, id_avaliador, justificacao_rejeicao) "
        "VALUES (?, '2026-12-01', 'Discussao no intervalo', ?, ?, ?)",
        (id_professor, estado, id_avaliador, justificacao),
    ).lastrowid


def nova_ocorrencia(conn, id_queixa, id_coordenador):
    return conn.execute(
        "INSERT INTO ocorrencia (id_queixa, id_utilizador, data_hora, descricao) "
        "VALUES (?, ?, '2026-12-02 10:00:00', 'Formalizada')",
        (id_queixa, id_coordenador),
    ).lastrowid
