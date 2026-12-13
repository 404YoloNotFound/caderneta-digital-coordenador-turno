# Base de Dados SQLite — Caderneta Digital do Coordenador de Turno

**Sprint 4 · Issues #4 (configurar SQLite) e #5 (modelos iniciais)**

## 1. Como usar

- Ficheiro da base de dados: `instance/caderneta.db` (definido em `config.py`; ignorado pelo Git).
- Esquema: `app/schema.sql`. Ligação: `app/database.py`. Modelos: `app/models/entidades.py`.
- Criar as tabelas: `flask --app run init-db` (ou `python -m app.database`). A aplicação também cria a base de dados no arranque se o ficheiro não existir.
- Num serviço ou rota: `from app.database import get_db` e `get_db().execute(...)`.
- As chaves estrangeiras estão sempre activas (`PRAGMA foreign_keys = ON`).
- Dados de exemplo para desenvolvimento: `python -m app.seed_dev` (idempotente; utilizadores `professor@exemplo.ao` e `coordenador@exemplo.ao`, palavra-passe `teste123`).
- **Atenção:** `CREATE TABLE IF NOT EXISTS` não altera tabelas já existentes. Quem já tem `instance/caderneta.db` criada com o esquema antigo deve apagá-la e correr `flask --app run init-db` (ou `python -m app.seed_dev`) para receber as novas restrições.

## 2. Tabelas

| Tabela | Finalidade | Requisitos |
|---|---|---|
| `utilizador` | Professores e coordenadores (`palavra_passe` guarda o hash) | RF01, RF02 |
| `turma` | Turmas (`designacao`, `ano_lectivo`) | modelo-dados §2.3 |
| `aluno` | Alunos; eliminação lógica (`ativo`, `eliminado_em`) | RF03–RF07, RN08, RN10 |
| `queixa` | Queixa submetida por um professor, com estado e justificação | RF08–RF16 |
| `queixa_aluno` | Alunos envolvidos numa queixa (N:M) | RF08, RF09 |
| `ocorrencia` | Ocorrência formalizada a partir de **uma** queixa aceite | RF17–RF25 |
| `aluno_ocorrencia` | Alunos associados à ocorrência (N:M) | RF19, RF26 |
| `medida` | Catálogo de medidas (predefinidas e personalizadas) | RF27, RF29 |
| `ocorrencia_medida` | Medidas aplicadas a uma ocorrência, com observações | RF28, RF30, RF31 |

## 3. Regras garantidas pela própria base de dados

- Rejeitar uma queixa exige justificação (RF14, RN03).
- Uma queixa avaliada guarda quem a avaliou (RNF08).
- Só se cria uma ocorrência a partir de uma queixa `ACEITE` (RN04), cada queixa origina no máximo uma ocorrência (RF20), e uma queixa com ocorrência não pode voltar a `PENDENTE` ou `REJEITADA` (trigger `trg_queixa_com_ocorrencia_fica_aceite`).
- Anular uma ocorrência exige justificação e o utilizador que anulou (RF24, RN07, RNF08). A ocorrência nunca é apagada (RF25, RN08).
- Um aluno com histórico não pode ser apagado fisicamente; usa-se `ativo = 0` (RF07, RN08). `ativo = 0` exige `eliminado_em` e `ativo = 1` exige-o vazio.
- `turma.ano_lectivo` é obrigatório, para que a unicidade de (`designacao`, `ano_lectivo`) funcione.
- Não há associações duplicadas aluno–ocorrência nem aluno–queixa.
- Uma ocorrência pode ter zero medidas (RF31, RN05).

## 4. Diferenças em relação a `docs/modelo-dados.md` (a validar pela equipa)

1. **Nova entidade `queixa`** (e `queixa_aluno`): o modelo-dados.md ainda não a tem, mas os requisitos RF08–RF16 e RF20 exigem-na.
2. **`ocorrencia`** ganhou `id_queixa`, justificação de anulação, `id_anulador` e estado `ATIVA`/`ANULADA` (RF20, RF24, RF25).
3. **`medida`** deixou de ter `id_ocorrencia`: passa a ser um catálogo, ligado às ocorrências por `ocorrencia_medida`. A razão é que RF27–RF30 pedem uma lista predefinida, medidas personalizadas e observações.
4. **`aluno`** tem eliminação lógica (RN08).

Se a equipa aprovar, estas alterações devem ser reflectidas em `docs/modelo-dados.md` (critério de actualização da secção 7 desse documento).

## 5. Pontos por confirmar

- A lista oficial de medidas predefinidas (requisitos §6). A lista actual em `MEDIDAS_PREDEFINIDAS` é **provisória**.
- Os campos obrigatórios do aluno. Por agora só `nome` é obrigatório; `numero_matricula` e `id_turma` são opcionais.
- Se a gestão de turmas faz parte da aplicação ou se serão apenas consultadas.
- Se a descrição da ocorrência deve preservar a original da queixa: já fica separada (a original está em `queixa.descricao`).
