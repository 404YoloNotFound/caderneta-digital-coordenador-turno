# Revisão da Base de Dados e dos Modelos — Sprint 4

**Autor:** Membro 4 (apoio à base de dados e aos modelos)

## 1. O que fiz

Li o esquema (`app/schema.sql`), a ligação à base de dados (`app/database.py`) e os modelos (`app/models/entidades.py`) e comparei tudo com `docs/requisitos.md` e `docs/modelo-dados.md`. No fim, falei com o Membro 3 e combinámos as alterações ao esquema que explico na secção 3.

O que concluí:

- O esquema cobre os requisitos RF01 a RF31 e as regras RN03, RN04, RN05, RN07, RN08 e RNF08.
- Os campos de cada modelo coincidem com as colunas da tabela correspondente. Escrevi um teste que verifica isto automaticamente.
- Acrescentei 34 testes (`tests/test_integridade_extra.py` e `tests/test_seed_dev.py`). A suite passou de 23 para 57 testes: 53 passam e 4 são `xfail`, que explico na secção 3.2.
- Criei o `app/seed_dev.py`, para a equipa poder testar com dados de exemplo.

## 2. Inconsistências que encontrei nos documentos

| # | O que encontrei | O que proponho | Quem decide |
|---|---|---|---|
| 1 | O `docs/modelo-dados.md` não tinha `queixa`, `queixa_aluno` nem `ocorrencia_medida`, e tinha a `medida` ligada directamente a uma ocorrência. | Já o actualizei para reflectir o esquema. | A equipa aprova |
| 2 | Os documentos e o código dizem "queixa", mas a instrução de contexto do projecto fala em "participação". | Escolhermos um termo e usá-lo em todo o lado. Mudar mais tarde obriga a renomear tabelas, modelos e testes. | A equipa |
| 3 | O `sprints/sprint-4.md` diz que os Membros 2 e 4 apoiam a base de dados, mas a divisão que recebi diz Membros 3 e 4. | Confirmar e corrigir o documento. | Coordenação |
| 4 | O `README.md` fala em "registo de ocorrências" mas não menciona as queixas. | Acrescentar as queixas às funcionalidades. | Membro 1 |
| 5 | O `pytest.ini` tinha um carácter invisível (BOM) e o `pytest` não arrancava. | Já corrigi. | Feito |
| 6 | O `requirements.txt` está guardado em UTF-16 e tem dependências indirectas. | Guardá-lo em UTF-8. Não lhe toquei porque é do Membro 2. | Membro 2 |

## 3. Regras de integridade

### 3.1 O que resolvemos no esquema

Combinei estas três alterações com o Membro 3 e apliquei-as em `app/schema.sql`.

| # | Problema | Como o resolvi |
|---|---|---|
| 1 | Uma queixa que já tinha ocorrência podia voltar a `PENDENTE` ou `REJEITADA` por `UPDATE` (RN02, RN04). | Criei o trigger `trg_queixa_com_ocorrencia_fica_aceite`. |
| 6 | O `UNIQUE(designacao, ano_lectivo)` não impedia duplicados quando o `ano_lectivo` era `NULL`. | Passei o `ano_lectivo` a `NOT NULL`, também no modelo `Turma`. |
| 7 | O `ativo` e o `eliminado_em` do aluno podiam ficar incoerentes (RN08). | Acrescentei um `CHECK`: `eliminado_em` só pode estar preenchido quando `ativo = 0`. |

**Atenção:** o `CREATE TABLE IF NOT EXISTS` não altera tabelas que já existem. Quem tiver uma `instance/caderneta.db` antiga deve apagá-la e correr `flask --app run init-db`. O trigger é criado mesmo em bases antigas, mas o `NOT NULL` e o `CHECK` não.

### 3.2 O que fica para a camada `app/services`

Estas regras não consegui pô-las na base de dados. Deixei um teste `xfail(strict=True)` para cada uma, para ficarem registadas. Se um dia o esquema passar a garanti-las, o teste "passa inesperadamente" e o `xfail` deve ser retirado.

| # | Regra | Requisito | Porque não ficou no esquema |
|---|---|---|---|
| 2 | Só um `PROFESSOR` submete queixas. | RN01 | O SQLite não permite um `CHECK` com consulta a outra tabela. |
| 3 | Só um `COORDENADOR` avalia, formaliza e anula. | RN04, RN07 | Pela mesma razão. |
| 4 | Uma queixa tem pelo menos um aluno. | RF08 | A queixa é criada antes de `queixa_aluno`, por isso tem de ser validado no serviço, na mesma transacção. |
| 5 | Os alunos da ocorrência vêm da queixa de origem. | RF19, RNF04 | Tem de ser validado ao formalizar a ocorrência. |

## 4. O que a equipa ainda tem de decidir

1. A lista oficial de medidas predefinidas. A que está em `MEDIDAS_PREDEFINIDAS` é provisória.
2. Os campos obrigatórios do aluno. Neste momento só o `nome` é obrigatório.
3. Se a gestão de turmas faz parte da aplicação.
4. Se um professor pode editar ou cancelar uma queixa pendente.
5. Se o coordenador pode devolver uma queixa para esclarecimentos. Isso exigiria um novo estado.
6. Se a descrição da ocorrência deve vir pré-preenchida com a da queixa.

## 5. Outras observações

- Os textos do código e das medidas estão sem acentos (por exemplo, "Advertencia"). Convém decidirmos se as medidas que o utilizador vê levam acentos, porque a `medida.descricao` é `UNIQUE`.
- As datas são texto ISO 8601, por isso o formato terá de ser mantido pelos serviços.

## 6. Dados de exemplo e testes

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
python -m pytest -v            # esperado: 53 passed, 4 xfailed
python -m app.seed_dev         # dados de exemplo (opcional, só para desenvolvimento)
```

O `seed_dev` cria um professor (`professor@exemplo.ao`) e um coordenador (`coordenador@exemplo.ao`), ambos com a palavra-passe `teste123`. Pode ser executado mais de uma vez sem duplicar dados.
