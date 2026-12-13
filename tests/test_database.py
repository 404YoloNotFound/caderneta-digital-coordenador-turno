import sqlite3

import pytest

from app import create_app
from app.database import MEDIDAS_PREDEFINIDAS, get_connection, get_db, init_db
from config import Config
from tests.conftest import (nova_ocorrencia, nova_queixa, novo_aluno, novo_utilizador)


def test_tabelas_criadas(db):
    nomes = {r["name"] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    esperadas = {"utilizador", "turma", "aluno", "queixa", "queixa_aluno", "ocorrencia",
                 "aluno_ocorrencia", "medida", "ocorrencia_medida"}
    assert esperadas <= nomes


def test_init_db_e_idempotente(tmp_path):
    caminho = str(tmp_path / "x.db")
    init_db(caminho)
    init_db(caminho)
    conn = get_connection(caminho)
    total = conn.execute("SELECT COUNT(*) FROM medida WHERE predefinida = 1").fetchone()[0]
    conn.close()
    assert total == len(MEDIDAS_PREDEFINIDAS)


def test_chaves_estrangeiras_activas(db):
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO queixa (id_professor, data_incidente, descricao) VALUES (999, '2026-12-01', 'x')")


def test_perfil_invalido_rejeitado(db):
    with pytest.raises(sqlite3.IntegrityError):
        novo_utilizador(db, "a@teste.ao", "ADMIN")


def test_email_unico(db):
    novo_utilizador(db, "a@teste.ao", "PROFESSOR")
    with pytest.raises(sqlite3.IntegrityError):
        novo_utilizador(db, "a@teste.ao", "COORDENADOR")


def test_rejeicao_exige_justificacao(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    with pytest.raises(sqlite3.IntegrityError):
        nova_queixa(db, prof, "REJEITADA", coord, None)
    with pytest.raises(sqlite3.IntegrityError):
        nova_queixa(db, prof, "REJEITADA", coord, "   ")
    nova_queixa(db, prof, "REJEITADA", coord, "Sem provas suficientes")


def test_avaliacao_exige_avaliador(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    with pytest.raises(sqlite3.IntegrityError):
        nova_queixa(db, prof, "ACEITE", None)


def test_ocorrencia_so_de_queixa_aceite(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    pendente = nova_queixa(db, prof)
    rejeitada = nova_queixa(db, prof, "REJEITADA", coord, "Sem provas")
    aceite = nova_queixa(db, prof, "ACEITE", coord)
    for q in (pendente, rejeitada):
        with pytest.raises(sqlite3.IntegrityError):
            nova_ocorrencia(db, q, coord)
    assert nova_ocorrencia(db, aceite, coord) > 0


def test_uma_ocorrencia_por_queixa(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    q = nova_queixa(db, prof, "ACEITE", coord)
    nova_ocorrencia(db, q, coord)
    with pytest.raises(sqlite3.IntegrityError):
        nova_ocorrencia(db, q, coord)


def test_anulacao_exige_justificacao_e_anulador(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("UPDATE ocorrencia SET estado='ANULADA' WHERE id_ocorrencia=?", (oc,))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("UPDATE ocorrencia SET estado='ANULADA', justificacao_anulacao='Duplicada' "
                   "WHERE id_ocorrencia=?", (oc,))
    db.execute("UPDATE ocorrencia SET estado='ANULADA', justificacao_anulacao='Duplicada', "
               "id_anulador=? WHERE id_ocorrencia=?", (coord, oc))
    # o registo continua na tabela (RF25)
    assert db.execute("SELECT estado FROM ocorrencia WHERE id_ocorrencia=?", (oc,)).fetchone()[0] == "ANULADA"


def test_ocorrencia_com_varios_alunos_e_sem_medida(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    for m in ("1", "2", "3"):
        db.execute("INSERT INTO aluno_ocorrencia VALUES (?, ?)", (novo_aluno(db, m), oc))
    assert db.execute("SELECT COUNT(*) FROM aluno_ocorrencia WHERE id_ocorrencia=?", (oc,)).fetchone()[0] == 3
    assert db.execute("SELECT COUNT(*) FROM ocorrencia_medida WHERE id_ocorrencia=?", (oc,)).fetchone()[0] == 0


def test_associacao_aluno_ocorrencia_nao_duplica(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    al = novo_aluno(db, "1")
    db.execute("INSERT INTO aluno_ocorrencia VALUES (?, ?)", (al, oc))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO aluno_ocorrencia VALUES (?, ?)", (al, oc))


def test_medidas_predefinidas_personalizadas_e_observacoes(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    predef = db.execute("SELECT id_medida FROM medida WHERE predefinida=1 LIMIT 1").fetchone()[0]
    custom = db.execute("INSERT INTO medida (descricao, predefinida) VALUES ('Trabalho comunitario', 0)").lastrowid
    db.execute("INSERT INTO ocorrencia_medida (id_ocorrencia, id_medida, observacoes) VALUES (?, ?, 'Primeira vez')", (oc, predef))
    db.execute("INSERT INTO ocorrencia_medida (id_ocorrencia, id_medida) VALUES (?, ?)", (oc, custom))
    assert db.execute("SELECT COUNT(*) FROM ocorrencia_medida WHERE id_ocorrencia=?", (oc,)).fetchone()[0] == 2


def test_aluno_com_historico_nao_pode_ser_apagado_mas_pode_ser_desactivado(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    al = novo_aluno(db, "1")
    db.execute("INSERT INTO aluno_ocorrencia VALUES (?, ?)", (al, oc))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("DELETE FROM aluno WHERE id_aluno=?", (al,))
    db.execute("UPDATE aluno SET ativo=0, eliminado_em=datetime('now') WHERE id_aluno=?", (al,))
    historico = db.execute("SELECT COUNT(*) FROM aluno_ocorrencia WHERE id_aluno=?", (al,)).fetchone()[0]
    assert historico == 1


def test_historico_do_aluno_inclui_ocorrencias_anuladas(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    al = novo_aluno(db, "1")
    oc1 = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    oc2 = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    for oc in (oc1, oc2):
        db.execute("INSERT INTO aluno_ocorrencia VALUES (?, ?)", (al, oc))
    db.execute("UPDATE ocorrencia SET estado='ANULADA', justificacao_anulacao='Erro', id_anulador=? "
               "WHERE id_ocorrencia=?", (coord, oc2))
    estados = [r["estado"] for r in db.execute(
        "SELECT o.estado FROM ocorrencia o JOIN aluno_ocorrencia ao ON ao.id_ocorrencia=o.id_ocorrencia "
        "WHERE ao.id_aluno=? ORDER BY o.id_ocorrencia", (al,))]
    assert estados == ["ATIVA", "ANULADA"]


# --- integracao com a aplicacao Flask (criterio da Sprint 4: ligacao a SQLite) ---

def _config_teste(caminho):
    class ConfigTeste(Config):
        DATABASE_PATH = caminho
        TESTING = True
    return ConfigTeste


def test_aplicacao_liga_a_base_de_dados(tmp_path):
    caminho = str(tmp_path / "app.db")
    app = create_app(_config_teste(caminho))
    with app.app_context():
        assert get_db().execute("SELECT 1").fetchone()[0] == 1
        assert get_db().execute("SELECT COUNT(*) FROM turma").fetchone()[0] == 0


def test_comando_init_db(tmp_path):
    caminho = str(tmp_path / "cli.db")
    app = create_app(_config_teste(caminho))
    resultado = app.test_cli_runner().invoke(args=["init-db"])
    assert resultado.exit_code == 0
    assert "inicializada" in resultado.output
