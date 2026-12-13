# Modelo de Dados — Caderneta Digital do Coordenador de Turno

## 1. Objectivo

Este documento apresenta o modelo lógico de dados da Caderneta Digital do Coordenador de Turno: entidades, atributos e relações.

**Estado:** versão revista na Sprint 4 (Membro 4) para ficar alinhada com a implementação em `app/schema.sql` e `app/models/entidades.py`. As alterações em relação à versão inicial estão marcadas com **(novo)** ou **(alterado)** e **aguardam validação da equipa**. A análise completa encontra-se em `docs/revisao-bd-modelos.md`.

## 2. Entidades

### 2.1 Utilizador

Pessoa autorizada a aceder ao sistema (RF01, RF02).

| Atributo | Descrição |
|---|---|
| id_utilizador | Identificador único. |
| nome | Nome do utilizador. |
| email | Email usado para identificação (único). |
| palavra_passe | Hash da credencial; nunca texto simples. |
| perfil | `PROFESSOR` ou `COORDENADOR`. **(alterado: perfis definidos)** |
| ativo | 1 = activo, 0 = desactivado. **(novo)** |
| criado_em | Data e hora de criação. **(novo)** |

### 2.2 Turma

| Atributo | Descrição |
|---|---|
| id_turma | Identificador único. |
| designacao | Nome ou código da turma. |
| ano_lectivo | Ano lectivo (obrigatório). |

A combinação `designacao` + `ano_lectivo` é única; o ano é obrigatório porque, com `NULL`, o SQLite não detecta duplicados. Falta confirmar se a gestão de turmas faz parte do âmbito.

### 2.3 Aluno

| Atributo | Descrição |
|---|---|
| id_aluno | Identificador único. |
| nome | Nome do aluno (obrigatório). |
| numero_matricula | Número de matrícula (opcional, único). |
| id_turma | Turma do aluno (opcional). |
| ativo | 1 = activo, 0 = eliminado logicamente. **(novo)** |
| eliminado_em | Data da eliminação lógica. **(novo)** |
| criado_em | Data e hora de criação. **(novo)** |

"Eliminar" um aluno (RF07, RN08) é uma eliminação **lógica** (`ativo = 0` com `eliminado_em` preenchido), para preservar o histórico. A base de dados impõe a coerência: `ativo = 1` exige `eliminado_em` vazio e `ativo = 0` exige-o preenchido.

### 2.4 Queixa **(novo)**

Participação submetida por um professor sobre um incidente (RF08–RF16). Esta entidade não existia na versão inicial, mas é exigida pelos requisitos.

| Atributo | Descrição |
|---|---|
| id_queixa | Identificador único. |
| id_professor | Professor que submeteu (RF10). |
| data_incidente | Data do incidente. |
| local | Local do incidente (opcional). |
| descricao | Descrição original; nunca é alterada pela ocorrência. |
| estado | `PENDENTE`, `ACEITE` ou `REJEITADA`. |
| justificacao_rejeicao | Obrigatória quando `REJEITADA` (RF14, RN03). |
| id_avaliador | Coordenador que avaliou (RNF08). |
| avaliada_em | Data e hora da avaliação. |
| criado_em | Data e hora de submissão. |

### 2.5 Queixa_Aluno **(novo)**

Alunos envolvidos numa queixa (N:M). Chave primária composta: `id_queixa` + `id_aluno`.

### 2.6 Ocorrência **(alterado)**

Registo formal criado pelo coordenador a partir de **uma** queixa aceite (RF17–RF25).

| Atributo | Descrição |
|---|---|
| id_ocorrencia | Identificador único. |
| id_queixa | Queixa de origem (única: uma queixa dá no máximo uma ocorrência, RF20). **(novo)** |
| id_utilizador | Coordenador que formalizou. |
| data_hora | Data e hora da formalização. |
| descricao | Descrição da ocorrência (pode complementar a da queixa, RF18). |
| estado | `ATIVA` ou `ANULADA`. |
| justificacao_anulacao | Obrigatória quando `ANULADA` (RF24, RN07). **(novo)** |
| id_anulador | Quem anulou (RNF08). **(novo)** |
| anulada_em | Data e hora da anulação. **(novo)** |
| criado_em / atualizado_em | Datas de criação e última actualização. **(novo)** |

Uma ocorrência anulada **nunca é apagada** (RF25, RN08).

### 2.7 Aluno_Ocorrencia

Alunos associados a uma ocorrência (N:M, RF19, RF26). Chave primária composta: `id_aluno` + `id_ocorrencia`.

### 2.8 Medida **(alterado)**

Passa a ser um **catálogo** de medidas, sem ligação directa a uma ocorrência (RF27, RF29).

| Atributo | Descrição |
|---|---|
| id_medida | Identificador único. |
| descricao | Descrição da medida (única). |
| predefinida | 1 = da lista predefinida, 0 = personalizada. |

### 2.9 Ocorrencia_Medida **(novo)**

Medidas aplicadas a uma ocorrência (RF28, RF30, RF31). Chave primária composta: `id_ocorrencia` + `id_medida`.

| Atributo | Descrição |
|---|---|
| id_ocorrencia | Ocorrência. |
| id_medida | Medida aplicada. |
| observacoes | Observações complementares (RF30). |
| aplicada_em | Data e hora de aplicação. |

Uma ocorrência pode não ter nenhuma medida (RF31, RN05).

## 3. Relações entre entidades

| Relação | Cardinalidade | Significado |
|---|---|---|
| Turma — Aluno | 1:N | Uma turma tem vários alunos; um aluno tem no máximo uma turma. |
| Utilizador (professor) — Queixa | 1:N | Um professor submete várias queixas. |
| Utilizador (coordenador) — Queixa | 1:N | Um coordenador avalia várias queixas. |
| Queixa — Aluno | N:M (`queixa_aluno`) | Uma queixa envolve um ou mais alunos. |
| Queixa — Ocorrência | 1:0..1 | Uma queixa aceite dá origem a, no máximo, uma ocorrência. |
| Utilizador (coordenador) — Ocorrência | 1:N | Quem formaliza e quem anula. |
| Aluno — Ocorrência | N:M (`aluno_ocorrencia`) | Histórico do aluno. |
| Ocorrência — Medida | N:M (`ocorrencia_medida`) | Zero ou mais medidas por ocorrência. |

## 4. Representação simplificada

```text
TURMA 1 ──< ALUNO >──< QUEIXA_ALUNO >── QUEIXA >── 1 UTILIZADOR (professor)
              │                            │ 1
              │                            │ 0..1
        ALUNO_OCORRENCIA                   │
              │                            ▼
              └──────────────────────< OCORRENCIA >── 1 UTILIZADOR (coordenador)
                                           │
                                  OCORRENCIA_MEDIDA
                                           │
                                         MEDIDA
```

## 5. Regras de integridade

Garantidas pela base de dados (ver `docs/base-de-dados.md`, secção 3):

- Chaves estrangeiras sempre activas.
- Rejeitar uma queixa exige justificação; avaliar exige avaliador.
- Só se cria ocorrência a partir de queixa `ACEITE`; cada queixa dá no máximo uma ocorrência; e uma queixa com ocorrência não pode deixar de estar `ACEITE`.
- Anular uma ocorrência exige justificação e anulador; nada é apagado fisicamente.
- Um aluno com histórico não pode ser apagado fisicamente.
- Sem associações duplicadas (aluno–queixa, aluno–ocorrência, ocorrência–medida).

**Não garantidas pela base de dados** (devem ser tratadas na camada `app/services`; ver `docs/revisao-bd-modelos.md`):

- Só professores submetem queixas (RN01); só coordenadores avaliam, formalizam e anulam (RN04, RN07).
- Uma queixa tem pelo menos um aluno (RF08).
- Os alunos de uma ocorrência pertencem à queixa de origem.

## 6. Pontos a validar

- Se a aplicação vai gerir turmas ou apenas consultá-las.
- Lista oficial de medidas predefinidas.
- Campos obrigatórios do aluno (hoje só `nome`).
- Se os professores podem editar ou cancelar queixas pendentes.
- Se o coordenador pode devolver uma queixa para esclarecimentos (novo estado?).

## 7. Critério de actualização

Actualizar o modelo quando forem adicionadas ou removidas entidades, atributos ou relações, ou quando as regras de negócio alterarem a estrutura dos dados. Alterações de interface sem impacto nos dados não exigem necessariamente a sua actualização.
