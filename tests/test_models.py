from app.models import (Aluno, EstadoQueixa, Medida, Ocorrencia, Queixa, Turma, Utilizador)
from tests.conftest import nova_ocorrencia, nova_queixa, novo_aluno, novo_utilizador


def test_utilizador_from_row(db):
    uid = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    u = Utilizador.from_row(db.execute("SELECT * FROM utilizador WHERE id_utilizador=?", (uid,)).fetchone())
    assert u.perfil == "COORDENADOR" and u.ativo == 1


def test_aluno_e_turma_from_row(db):
    t = db.execute("INSERT INTO turma (designacao, ano_lectivo) VALUES ('10A', '2026')").lastrowid
    a = db.execute("INSERT INTO aluno (nome, numero_matricula, id_turma) VALUES ('Aluno X', 'M1', ?)", (t,)).lastrowid
    aluno = Aluno.from_row(db.execute("SELECT * FROM aluno WHERE id_aluno=?", (a,)).fetchone())
    turma = Turma.from_row(db.execute("SELECT * FROM turma WHERE id_turma=?", (t,)).fetchone())
    assert aluno.id_turma == turma.id_turma and turma.designacao == "10A"


def test_queixa_e_ocorrencia_from_row(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    q = nova_queixa(db, prof, "ACEITE", coord)
    oc = nova_ocorrencia(db, q, coord)
    queixa = Queixa.from_row(db.execute("SELECT * FROM queixa WHERE id_queixa=?", (q,)).fetchone())
    ocorrencia = Ocorrencia.from_row(db.execute("SELECT * FROM ocorrencia WHERE id_ocorrencia=?", (oc,)).fetchone())
    assert queixa.estado == EstadoQueixa.ACEITE
    assert ocorrencia.id_queixa == queixa.id_queixa and ocorrencia.estado == "ATIVA"


def test_medida_from_row_e_none(db):
    m = Medida.from_row(db.execute("SELECT * FROM medida LIMIT 1").fetchone())
    assert m.predefinida == 1
    assert Medida.from_row(None) is None
