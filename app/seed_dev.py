"""Dados de exemplo para DESENVOLVIMENTO (nao usar em producao).

Uso (na raiz do projecto):
    python -m app.seed_dev            # usa instance/caderneta.db
    python -m app.seed_dev caminho.db # usa outra base de dados

Cria 1 professor, 1 coordenador, 1 turma, 3 alunos e 3 queixas (pendente, rejeitada e aceite);
a queixa aceite origina uma ocorrencia com 2 alunos e uma medida. E seguro correr mais de
uma vez: se os dados ja existirem, nao faz nada.
Palavra-passe de ambos os utilizadores: "teste123" (guardada como hash).
"""
import sys

from werkzeug.security import generate_password_hash

from app.database import get_connection, init_db

PALAVRA_PASSE = "teste123"


def seed(db_path=None):
    """Insere os dados de exemplo. Devolve True se inseriu, False se ja existiam."""
    init_db(db_path)
    conn = get_connection(db_path)
    try:
        if conn.execute("SELECT 1 FROM utilizador WHERE email = 'professor@exemplo.ao'").fetchone():
            return False
        hash_ = generate_password_hash(PALAVRA_PASSE)
        prof = conn.execute(
            "INSERT INTO utilizador (nome, email, palavra_passe, perfil) VALUES (?, ?, ?, 'PROFESSOR')",
            ("Professor Exemplo", "professor@exemplo.ao", hash_)).lastrowid
        coord = conn.execute(
            "INSERT INTO utilizador (nome, email, palavra_passe, perfil) VALUES (?, ?, ?, 'COORDENADOR')",
            ("Coordenador Exemplo", "coordenador@exemplo.ao", hash_)).lastrowid
        turma = conn.execute(
            "INSERT INTO turma (designacao, ano_lectivo) VALUES ('10A', '2026/2027')").lastrowid
        alunos = [conn.execute(
            "INSERT INTO aluno (nome, numero_matricula, id_turma) VALUES (?, ?, ?)",
            (nome, mat, turma)).lastrowid
            for nome, mat in (("Aluno Um", "M001"), ("Aluno Dois", "M002"), ("Aluno Tres", "M003"))]

        def queixa(descricao, estado="PENDENTE", avaliador=None, justificacao=None, ids=()):
            q = conn.execute(
                "INSERT INTO queixa (id_professor, data_incidente, local, descricao, estado, "
                "id_avaliador, justificacao_rejeicao) VALUES (?, '2026-12-01', 'Patio', ?, ?, ?, ?)",
                (prof, descricao, estado, avaliador, justificacao)).lastrowid
            conn.executemany("INSERT INTO queixa_aluno VALUES (?, ?)", [(q, a) for a in ids])
            return q

        queixa("Queixa pendente de avaliacao", ids=alunos[:1])
        queixa("Queixa rejeitada", "REJEITADA", coord, "Sem provas suficientes", ids=alunos[2:])
        aceite = queixa("Discussao no intervalo", "ACEITE", coord, ids=alunos[:2])
        oc = conn.execute(
            "INSERT INTO ocorrencia (id_queixa, id_utilizador, data_hora, descricao) "
            "VALUES (?, ?, '2026-12-02 10:00:00', 'Discussao formalizada pelo coordenador')",
            (aceite, coord)).lastrowid
        conn.executemany("INSERT INTO aluno_ocorrencia VALUES (?, ?)", [(a, oc) for a in alunos[:2]])
        medida = conn.execute("SELECT id_medida FROM medida WHERE predefinida = 1 LIMIT 1").fetchone()[0]
        conn.execute("INSERT INTO ocorrencia_medida (id_ocorrencia, id_medida, observacoes) "
                     "VALUES (?, ?, 'Primeira ocorrencia')", (oc, medida))
        conn.commit()
        return True
    finally:
        conn.close()


if __name__ == "__main__":
    caminho = sys.argv[1] if len(sys.argv) > 1 else None
    print("Dados de exemplo inseridos." if seed(caminho) else "Dados de exemplo ja existem; nada a fazer.")
