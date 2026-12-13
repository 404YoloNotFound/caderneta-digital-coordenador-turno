-- Esquema da base de dados SQLite - Caderneta Digital do Coordenador de Turno
-- Baseado em docs/requisitos.md (RF01-RF31, RN01-RN10, RNF04/RNF08) e docs/modelo-dados.md.
-- Datas guardadas como texto ISO 8601 (AAAA-MM-DD ou AAAA-MM-DD HH:MM:SS).

CREATE TABLE IF NOT EXISTS utilizador (
    id_utilizador   INTEGER PRIMARY KEY AUTOINCREMENT,
    nome            TEXT NOT NULL,
    email           TEXT NOT NULL UNIQUE,
    palavra_passe   TEXT NOT NULL,   -- hash; nunca texto simples
    perfil          TEXT NOT NULL CHECK (perfil IN ('PROFESSOR', 'COORDENADOR')),
    ativo           INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0, 1)),
    criado_em       TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS turma (
    id_turma        INTEGER PRIMARY KEY AUTOINCREMENT,
    designacao      TEXT NOT NULL,
    ano_lectivo     TEXT NOT NULL,   -- obrigatorio: com NULL o UNIQUE nao impedia duplicados
    UNIQUE (designacao, ano_lectivo)
);

-- "Eliminar" um aluno (RF07/RN08) e uma eliminacao logica: ativo = 0.
-- A eliminacao fisica e impedida pelas chaves estrangeiras quando ha historico.
CREATE TABLE IF NOT EXISTS aluno (
    id_aluno          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome              TEXT NOT NULL,
    numero_matricula  TEXT UNIQUE,
    id_turma          INTEGER REFERENCES turma(id_turma),
    ativo             INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0, 1)),
    eliminado_em      TEXT,
    criado_em         TEXT NOT NULL DEFAULT (datetime('now')),
    -- coerencia da eliminacao logica: aluno inactivo tem data de eliminacao e vice-versa.
    CHECK ((ativo = 1 AND eliminado_em IS NULL) OR (ativo = 0 AND eliminado_em IS NOT NULL))
);

-- Queixa submetida por um professor (RF08-RF16).
CREATE TABLE IF NOT EXISTS queixa (
    id_queixa              INTEGER PRIMARY KEY AUTOINCREMENT,
    id_professor           INTEGER NOT NULL REFERENCES utilizador(id_utilizador),
    data_incidente         TEXT NOT NULL,
    local                  TEXT,
    descricao              TEXT NOT NULL,
    estado                 TEXT NOT NULL DEFAULT 'PENDENTE'
                           CHECK (estado IN ('PENDENTE', 'ACEITE', 'REJEITADA')),
    justificacao_rejeicao  TEXT,
    id_avaliador           INTEGER REFERENCES utilizador(id_utilizador),
    avaliada_em            TEXT,
    criado_em              TEXT NOT NULL DEFAULT (datetime('now')),
    -- RF14/RN03: rejeitar exige justificacao.
    CHECK (estado <> 'REJEITADA'
           OR (justificacao_rejeicao IS NOT NULL AND length(trim(justificacao_rejeicao)) > 0)),
    -- RNF08: quem avaliou fica registado.
    CHECK (estado = 'PENDENTE' OR id_avaliador IS NOT NULL)
);

CREATE TABLE IF NOT EXISTS queixa_aluno (
    id_queixa   INTEGER NOT NULL REFERENCES queixa(id_queixa),
    id_aluno    INTEGER NOT NULL REFERENCES aluno(id_aluno),
    PRIMARY KEY (id_queixa, id_aluno)
);

-- Ocorrencia formalizada pelo coordenador a partir de uma queixa aceite (RF17-RF26).
-- A descricao original fica na queixa; a da ocorrencia pode ser complementada (RF18).
CREATE TABLE IF NOT EXISTS ocorrencia (
    id_ocorrencia          INTEGER PRIMARY KEY AUTOINCREMENT,
    id_queixa              INTEGER NOT NULL UNIQUE REFERENCES queixa(id_queixa),
    id_utilizador          INTEGER NOT NULL REFERENCES utilizador(id_utilizador),
    data_hora              TEXT NOT NULL,
    descricao              TEXT NOT NULL,
    estado                 TEXT NOT NULL DEFAULT 'ATIVA' CHECK (estado IN ('ATIVA', 'ANULADA')),
    justificacao_anulacao  TEXT,
    id_anulador            INTEGER REFERENCES utilizador(id_utilizador),
    anulada_em             TEXT,
    criado_em              TEXT NOT NULL DEFAULT (datetime('now')),
    atualizado_em          TEXT NOT NULL DEFAULT (datetime('now')),
    -- RF24/RN07: anular exige justificacao e identifica quem anulou (RNF08).
    -- RF25/RN08: nunca se apaga; a ocorrencia anulada continua na tabela.
    CHECK (estado <> 'ANULADA'
           OR (justificacao_anulacao IS NOT NULL
               AND length(trim(justificacao_anulacao)) > 0
               AND id_anulador IS NOT NULL))
);

-- RN04: so se formaliza uma ocorrencia a partir de uma queixa ACEITE.
CREATE TRIGGER IF NOT EXISTS trg_ocorrencia_so_de_queixa_aceite
BEFORE INSERT ON ocorrencia
WHEN (SELECT estado FROM queixa WHERE id_queixa = NEW.id_queixa) IS NOT 'ACEITE'
BEGIN
    SELECT RAISE(ABORT, 'Apenas queixas aceites podem ser formalizadas como ocorrencias');
END;

-- RN02/RN04: uma queixa que ja originou uma ocorrencia nao pode deixar de estar ACEITE.
CREATE TRIGGER IF NOT EXISTS trg_queixa_com_ocorrencia_fica_aceite
BEFORE UPDATE OF estado ON queixa
WHEN NEW.estado <> 'ACEITE'
     AND EXISTS (SELECT 1 FROM ocorrencia WHERE id_queixa = NEW.id_queixa)
BEGIN
    SELECT RAISE(ABORT, 'Uma queixa com ocorrencia formalizada tem de permanecer ACEITE');
END;

CREATE TABLE IF NOT EXISTS aluno_ocorrencia (
    id_aluno       INTEGER NOT NULL REFERENCES aluno(id_aluno),
    id_ocorrencia  INTEGER NOT NULL REFERENCES ocorrencia(id_ocorrencia),
    PRIMARY KEY (id_aluno, id_ocorrencia)
);

-- Catalogo de medidas: predefinidas (predefinida = 1) e personalizadas (0), RF27 e RF29.
CREATE TABLE IF NOT EXISTS medida (
    id_medida    INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao    TEXT NOT NULL UNIQUE,
    predefinida  INTEGER NOT NULL DEFAULT 0 CHECK (predefinida IN (0, 1))
);

-- RF28, RF30, RF31: zero, uma ou varias medidas por ocorrencia, com observacoes.
CREATE TABLE IF NOT EXISTS ocorrencia_medida (
    id_ocorrencia  INTEGER NOT NULL REFERENCES ocorrencia(id_ocorrencia),
    id_medida      INTEGER NOT NULL REFERENCES medida(id_medida),
    observacoes    TEXT,
    aplicada_em    TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (id_ocorrencia, id_medida)
);

CREATE INDEX IF NOT EXISTS idx_queixa_professor        ON queixa(id_professor);
CREATE INDEX IF NOT EXISTS idx_queixa_estado           ON queixa(estado);
CREATE INDEX IF NOT EXISTS idx_aluno_turma             ON aluno(id_turma);
CREATE INDEX IF NOT EXISTS idx_ocorrencia_estado       ON ocorrencia(estado);
CREATE INDEX IF NOT EXISTS idx_aluno_ocorrencia_aluno  ON aluno_ocorrencia(id_aluno);
