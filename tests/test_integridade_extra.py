"""Testes adicionais de integridade da base de dados e dos modelos (Sprint 4 - Membro 4).

Complementam tests/test_database.py e tests/test_models.py sem os alterar.
Os testes marcados com xfail(strict=True) documentam LIMITACOES CONHECIDAS do esquema:
regras que a base de dados NAO garante e que terao de ser tratadas na camada
app/services (ver docs/revisao-bd-modelos.md). Se um dia o esquema passar a garanti-las,
o teste "passa inesperadamente" e o xfail deve ser removido.
"""
import sqlite3
from dataclasses import fields

import pytest

from app.models import (Aluno, EstadoOcorrencia, EstadoQueixa, Medida, Ocorrencia,
                        OcorrenciaMedida, Perfil, Queixa, Turma, Utilizador)
from tests.conftest import nova_ocorrencia, nova_queixa, novo_aluno, novo_utilizador


@pytest.fixture
def pessoas(db):
    prof = novo_utilizador(db, "p@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    return prof, coord


# ---------------------------------------------------------------- queixa_aluno

def test_queixa_com_varios_alunos(db, pessoas):
    prof, _ = pessoas
    q = nova_queixa(db, prof)
    for m in ("1", "2"):
        db.execute("INSERT INTO queixa_aluno VALUES (?, ?)", (q, novo_aluno(db, m)))
    assert db.execute("SELECT COUNT(*) FROM queixa_aluno WHERE id_queixa=?", (q,)).fetchone()[0] == 2


def test_queixa_aluno_nao_duplica(db, pessoas):
    prof, _ = pessoas
    q, a = nova_queixa(db, prof), novo_aluno(db, "1")
    db.execute("INSERT INTO queixa_aluno VALUES (?, ?)", (q, a))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO queixa_aluno VALUES (?, ?)", (q, a))


def test_queixa_aluno_exige_aluno_e_queixa_existentes(db, pessoas):
    prof, _ = pessoas
    q, a = nova_queixa(db, prof), novo_aluno(db, "1")
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO queixa_aluno VALUES (?, 999)", (q,))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO queixa_aluno VALUES (999, ?)", (a,))


# ------------------------------------------------------------------- unicidade

def test_matricula_unica_mas_varios_alunos_sem_matricula(db):
    db.execute("INSERT INTO aluno (nome, numero_matricula) VALUES ('A', 'M1')")
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO aluno (nome, numero_matricula) VALUES ('B', 'M1')")
    # NULL nao conta como duplicado em SQLite: a matricula e opcional (a confirmar pela equipa)
    db.execute("INSERT INTO aluno (nome) VALUES ('C')")
    db.execute("INSERT INTO aluno (nome) VALUES ('D')")


def test_turma_unica_por_designacao_e_ano(db):
    db.execute("INSERT INTO turma (designacao, ano_lectivo) VALUES ('10A', '2026')")
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO turma (designacao, ano_lectivo) VALUES ('10A', '2026')")
    db.execute("INSERT INTO turma (designacao, ano_lectivo) VALUES ('10A', '2027')")


def test_turma_exige_ano_lectivo(db):
    # com ano_lectivo NULL o UNIQUE nao impediria duplicados (comportamento do SQLite)
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO turma (designacao) VALUES ('10A')")


def test_aluno_eliminacao_logica_coerente(db):
    with pytest.raises(sqlite3.IntegrityError):  # inactivo sem data
        db.execute("INSERT INTO aluno (nome, ativo) VALUES ('X', 0)")
    with pytest.raises(sqlite3.IntegrityError):  # activo com data de eliminacao
        db.execute("INSERT INTO aluno (nome, ativo, eliminado_em) VALUES ('Y', 1, '2026-12-01')")
    db.execute("INSERT INTO aluno (nome, ativo, eliminado_em) VALUES ('Z', 0, '2026-12-01')")


def test_medida_descricao_unica(db):
    db.execute("INSERT INTO medida (descricao) VALUES ('Trabalho comunitario')")
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO medida (descricao) VALUES ('Trabalho comunitario')")


def test_ocorrencia_medida_nao_duplica_e_exige_medida_existente(db, pessoas):
    prof, coord = pessoas
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    m = db.execute("SELECT id_medida FROM medida LIMIT 1").fetchone()[0]
    db.execute("INSERT INTO ocorrencia_medida (id_ocorrencia, id_medida) VALUES (?, ?)", (oc, m))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO ocorrencia_medida (id_ocorrencia, id_medida) VALUES (?, ?)", (oc, m))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO ocorrencia_medida (id_ocorrencia, id_medida) VALUES (?, 999)", (oc,))


# --------------------------------------------------- valores invalidos (CHECK)

@pytest.mark.parametrize("sql", [
    "INSERT INTO aluno (nome, ativo) VALUES ('X', 2)",
    "INSERT INTO utilizador (nome, email, palavra_passe, perfil, ativo) VALUES ('X','x@t.ao','h','PROFESSOR',5)",
    "INSERT INTO medida (descricao, predefinida) VALUES ('X', 3)",
])
def test_flags_so_aceitam_0_ou_1(db, sql):
    with pytest.raises(sqlite3.IntegrityError):
        db.execute(sql)


def test_estados_invalidos_rejeitados(db, pessoas):
    prof, coord = pessoas
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO queixa (id_professor, data_incidente, descricao, estado) "
                   "VALUES (?, '2026-12-01', 'x', 'ARQUIVADA')", (prof,))
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("UPDATE ocorrencia SET estado='APAGADA' WHERE id_ocorrencia=?", (oc,))


def test_campos_obrigatorios_da_queixa(db, pessoas):
    prof, _ = pessoas
    with pytest.raises(sqlite3.IntegrityError):  # sem descricao
        db.execute("INSERT INTO queixa (id_professor, data_incidente) VALUES (?, '2026-12-01')", (prof,))
    with pytest.raises(sqlite3.IntegrityError):  # sem data do incidente
        db.execute("INSERT INTO queixa (id_professor, descricao) VALUES (?, 'x')", (prof,))


# ----------------------------------------- preservacao do historico (RF25, RN08)

def test_queixa_com_ocorrencia_nao_pode_ser_apagada(db, pessoas):
    prof, coord = pessoas
    q = nova_queixa(db, prof, "ACEITE", coord)
    nova_ocorrencia(db, q, coord)
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("DELETE FROM queixa WHERE id_queixa=?", (q,))


def test_ocorrencia_com_alunos_nao_pode_ser_apagada(db, pessoas):
    prof, coord = pessoas
    oc = nova_ocorrencia(db, nova_queixa(db, prof, "ACEITE", coord), coord)
    db.execute("INSERT INTO aluno_ocorrencia VALUES (?, ?)", (novo_aluno(db, "1"), oc))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("DELETE FROM ocorrencia WHERE id_ocorrencia=?", (oc,))


def test_ocorrencia_anulada_mantem_ligacao_a_queixa_original(db, pessoas):
    prof, coord = pessoas
    q = nova_queixa(db, prof, "ACEITE", coord)
    oc = nova_ocorrencia(db, q, coord)
    db.execute("UPDATE ocorrencia SET estado='ANULADA', justificacao_anulacao='Erro', id_anulador=? "
               "WHERE id_ocorrencia=?", (coord, oc))
    linha = db.execute("SELECT o.estado, q.estado AS estado_queixa, q.descricao FROM ocorrencia o "
                       "JOIN queixa q ON q.id_queixa = o.id_queixa WHERE o.id_ocorrencia=?", (oc,)).fetchone()
    assert linha["estado"] == "ANULADA" and linha["estado_queixa"] == "ACEITE"
    assert linha["descricao"] == "Discussao no intervalo"


def test_professor_consulta_ocorrencias_das_suas_queixas(db):
    p1 = novo_utilizador(db, "p1@teste.ao", "PROFESSOR")
    p2 = novo_utilizador(db, "p2@teste.ao", "PROFESSOR")
    coord = novo_utilizador(db, "c@teste.ao", "COORDENADOR")
    oc1 = nova_ocorrencia(db, nova_queixa(db, p1, "ACEITE", coord), coord)
    nova_ocorrencia(db, nova_queixa(db, p2, "ACEITE", coord), coord)
    ids = [r[0] for r in db.execute(
        "SELECT o.id_ocorrencia FROM ocorrencia o JOIN queixa q ON q.id_queixa=o.id_queixa "
        "WHERE q.id_professor=?", (p1,))]
    assert ids == [oc1]


# ---------------------------------------- limitacoes conhecidas (-> camada services)

def test_queixa_com_ocorrencia_nao_muda_de_estado(db, pessoas):
    prof, coord = pessoas
    q = nova_queixa(db, prof, "ACEITE", coord)
    nova_ocorrencia(db, q, coord)
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("UPDATE queixa SET estado='PENDENTE' WHERE id_queixa=?", (q,))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("UPDATE queixa SET estado='REJEITADA', justificacao_rejeicao='x' WHERE id_queixa=?", (q,))


def test_queixa_sem_ocorrencia_pode_mudar_de_estado(db, pessoas):
    prof, coord = pessoas
    q = nova_queixa(db, prof)
    db.execute("UPDATE queixa SET estado='ACEITE', id_avaliador=? WHERE id_queixa=?", (coord, q))
    assert db.execute("SELECT estado FROM queixa WHERE id_queixa=?", (q,)).fetchone()[0] == "ACEITE"


@pytest.mark.xfail(strict=True, reason="Nada impede que o autor de uma queixa nao seja PROFESSOR")
def test_queixa_so_de_professor(db, pessoas):
    _, coord = pessoas
    with pytest.raises(sqlite3.IntegrityError):
        nova_queixa(db, coord)


@pytest.mark.xfail(strict=True, reason="Nada impede que a ocorrencia seja formalizada por um PROFESSOR")
def test_ocorrencia_so_de_coordenador(db, pessoas):
    prof, coord = pessoas
    q = nova_queixa(db, prof, "ACEITE", coord)
    with pytest.raises(sqlite3.IntegrityError):
        nova_ocorrencia(db, q, prof)


@pytest.mark.xfail(strict=True, reason="RF08 pede 'um ou mais alunos', mas o esquema permite queixas sem alunos")
def test_queixa_sem_alunos_deveria_ser_invalida(db, pessoas):
    prof, _ = pessoas
    q = nova_queixa(db, prof)
    n = db.execute("SELECT COUNT(*) FROM queixa_aluno WHERE id_queixa=?", (q,)).fetchone()[0]
    assert n >= 1


@pytest.mark.xfail(strict=True, reason="Os alunos da ocorrencia nao tem de ser os alunos da queixa de origem")
def test_alunos_da_ocorrencia_devem_pertencer_a_queixa(db, pessoas):
    prof, coord = pessoas
    q = nova_queixa(db, prof, "ACEITE", coord)
    oc = nova_ocorrencia(db, q, coord)
    estranho = novo_aluno(db, "99")  # nao esta em queixa_aluno
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO aluno_ocorrencia VALUES (?, ?)", (estranho, oc))


# ------------------------------------------- coerencia modelos <-> esquema SQL

MODELOS = {"utilizador": Utilizador, "turma": Turma, "aluno": Aluno, "queixa": Queixa,
           "ocorrencia": Ocorrencia, "medida": Medida, "ocorrencia_medida": OcorrenciaMedida}


@pytest.mark.parametrize("tabela,modelo", MODELOS.items())
def test_campos_do_modelo_iguais_as_colunas_da_tabela(db, tabela, modelo):
    colunas = {r["name"] for r in db.execute(f"PRAGMA table_info({tabela})")}
    assert {f.name for f in fields(modelo)} == colunas


def test_constantes_dos_modelos_aceites_pela_base_de_dados(db, pessoas):
    prof, coord = pessoas
    for perfil in (Perfil.PROFESSOR, Perfil.COORDENADOR):
        novo_utilizador(db, perfil.lower() + "@x.ao", perfil)
    nova_queixa(db, prof, EstadoQueixa.PENDENTE)
    q = nova_queixa(db, prof, EstadoQueixa.ACEITE, coord)
    nova_queixa(db, prof, EstadoQueixa.REJEITADA, coord, "Sem provas")
    oc = nova_ocorrencia(db, q, coord)
    db.execute("UPDATE ocorrencia SET estado=?, justificacao_anulacao='x', id_anulador=? "
               "WHERE id_ocorrencia=?", (EstadoOcorrencia.ANULADA, coord, oc))


def test_from_row_ignora_colunas_extra(db):
    row = db.execute("SELECT id_medida, descricao, predefinida, 'extra' AS lixo FROM medida LIMIT 1").fetchone()
    assert Medida.from_row(row).descricao
