"""Modelos iniciais: uma dataclass por tabela de app/schema.sql.

Representam as linhas da base de dados (nomes alinhados com docs/modelo-dados.md).
A logica de negocio (aceitar queixa, formalizar/anular ocorrencia, ...) pertence
a camada app/services e sera implementada nas proximas sprints.
"""
from dataclasses import dataclass, fields
from typing import Optional


class Perfil:
    PROFESSOR = "PROFESSOR"
    COORDENADOR = "COORDENADOR"


class EstadoQueixa:
    PENDENTE = "PENDENTE"
    ACEITE = "ACEITE"
    REJEITADA = "REJEITADA"


class EstadoOcorrencia:
    ATIVA = "ATIVA"
    ANULADA = "ANULADA"


class _Base:
    @classmethod
    def from_row(cls, row):
        """Cria o objecto a partir de uma sqlite3.Row (ou devolve None)."""
        if row is None:
            return None
        colunas = row.keys()
        return cls(**{f.name: row[f.name] for f in fields(cls) if f.name in colunas})


@dataclass
class Utilizador(_Base):
    id_utilizador: Optional[int]
    nome: str
    email: str
    palavra_passe: str
    perfil: str
    ativo: int = 1
    criado_em: Optional[str] = None


@dataclass
class Turma(_Base):
    id_turma: Optional[int]
    designacao: str
    ano_lectivo: Optional[str] = None


@dataclass
class Aluno(_Base):
    id_aluno: Optional[int]
    nome: str
    numero_matricula: Optional[str] = None
    id_turma: Optional[int] = None
    ativo: int = 1
    eliminado_em: Optional[str] = None
    criado_em: Optional[str] = None


@dataclass
class Queixa(_Base):
    id_queixa: Optional[int]
    id_professor: int
    data_incidente: str
    descricao: str
    local: Optional[str] = None
    estado: str = EstadoQueixa.PENDENTE
    justificacao_rejeicao: Optional[str] = None
    id_avaliador: Optional[int] = None
    avaliada_em: Optional[str] = None
    criado_em: Optional[str] = None


@dataclass
class Ocorrencia(_Base):
    id_ocorrencia: Optional[int]
    id_queixa: int
    id_utilizador: int
    data_hora: str
    descricao: str
    estado: str = EstadoOcorrencia.ATIVA
    justificacao_anulacao: Optional[str] = None
    id_anulador: Optional[int] = None
    anulada_em: Optional[str] = None
    criado_em: Optional[str] = None
    atualizado_em: Optional[str] = None


@dataclass
class Medida(_Base):
    id_medida: Optional[int]
    descricao: str
    predefinida: int = 0


@dataclass
class OcorrenciaMedida(_Base):
    id_ocorrencia: int
    id_medida: int
    observacoes: Optional[str] = None
    aplicada_em: Optional[str] = None