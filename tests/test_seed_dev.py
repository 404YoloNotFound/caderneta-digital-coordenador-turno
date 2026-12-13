from app.database import get_connection
from app.seed_dev import seed


def test_seed_cria_dados_coerentes_e_e_idempotente(tmp_path):
    caminho = str(tmp_path / "seed.db")
    assert seed(caminho) is True
    assert seed(caminho) is False  # segunda execucao nao duplica
    conn = get_connection(caminho)
    try:
        contar = lambda t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        assert (contar("utilizador"), contar("aluno"), contar("queixa"), contar("ocorrencia")) == (2, 3, 3, 1)
        assert contar("aluno_ocorrencia") == 2 and contar("ocorrencia_medida") == 1
        assert conn.execute("SELECT palavra_passe FROM utilizador LIMIT 1").fetchone()[0] != "teste123"
    finally:
        conn.close()
