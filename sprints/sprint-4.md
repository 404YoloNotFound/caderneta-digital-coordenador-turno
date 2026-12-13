# Sprint 4 — Arquitectura e Preparação do Backend

**Projecto:** Caderneta Digital — Gestão do Coordenador de Turno  
**Sprint:** 4  
**Estado:** Planeada

## 1. Objectivo da Sprint

A quarta sprint tem como principal objectivo definir a arquitectura inicial do sistema e preparar o ambiente de desenvolvimento para o início da implementação do backend.

Nesta fase, pretende-se estabelecer a organização geral do projecto, configurar as ferramentas necessárias e preparar a estrutura sobre a qual serão desenvolvidas as funcionalidades nas próximas sprints.

## 2. Trabalho planeado

Durante esta sprint, a equipa prevê realizar as seguintes actividades:

| Issue | Actividade | Responsável |
|---|---|---|
| #0 | Definir e documentar a arquitectura do sistema | Membro 1 |
| #1 | Preparar o ambiente de desenvolvimento | Membro 2 |
| #2 | Criar a estrutura inicial do projecto | Membro 1 |
| #3 | Implementar a inicialização da aplicação Flask | Membro 2 |
| #4 | Configurar a base de dados SQLite | Membro 3 |
| #5 | Preparar os modelos iniciais de dados | Membro 3 |

Os membros 2 e 4 prestarão apoio nas actividades relacionadas com a configuração da base de dados e preparação dos modelos de dados, conforme a necessidade.

## 3. Resultados esperados

No final da sprint, espera-se que a equipa tenha:

- A arquitectura inicial do sistema definida e documentada.
- O ambiente virtual Python preparado e as dependências instaladas.
- O ficheiro `requirements.txt` criado.
- A estrutura inicial de pastas e ficheiros do projecto.
- A aplicação Flask inicializada e em condições de execução.
- A ligação à base de dados SQLite configurada.
- Os primeiros modelos de dados preparados, de acordo com os requisitos e o modelo de dados do sistema.

## 4. Critérios de conclusão

Considera-se que as actividades foram concluídas quando:

- A arquitectura estiver documentada e compreendida pela equipa.
- Os membros conseguirem preparar o ambiente de desenvolvimento seguindo as instruções definidas.
- A estrutura do projecto estiver organizada.
- A aplicação Flask executar sem erros de inicialização.
- A aplicação conseguir estabelecer ligação à base de dados SQLite.
- Os modelos iniciais estiverem definidos e coerentes com a documentação dos requisitos.

## 5. Actividades fora do âmbito desta Sprint

Tendo em conta o tempo disponível e os objectivos definidos, não se prevê concluir nesta sprint a implementação das seguintes funcionalidades:

- Autenticação e gestão de sessões.
- Submissão e avaliação de queixas.
- Formalização e gestão de ocorrências.
- Aplicação e gestão de medidas.
- Gestão funcional dos estudantes.
- Integração completa das interfaces com a base de dados.

Estas funcionalidades serão consideradas no planeamento das próximas sprints.

## 6. Retrospectiva da Sprint

Esta secção será preenchida no final da sprint, tendo em conta o trabalho efectivamente realizado pela equipa.

Serão registados:

- As actividades concluídas.
- As actividades parcialmente concluídas ou não realizadas.
- As dificuldades encontradas durante o desenvolvimento.
- As alterações efectuadas ao planeamento inicial.
- Os aspectos que a equipa considera que devem ser melhorados nas próximas sprints.

## 7. Estado final da Sprint

**Estado:** A preencher no final da sprint.

A avaliação final deverá reflectir o progresso real da equipa, independentemente do que estava inicialmente planeado.


## 8. Registo do Membro 3 (Arsénio)

### Reunião diária – 13/12/2026
- **Fiz:** esquema SQLite (9 tabelas), ligação `get_db`, comando `init-db`, modelos iniciais e 21 testes; PR #14 aberto (issue #10).
- **Vou fazer:** corrigir o que os revisores pedirem no PR #14 e rever o PR de um colega.
- **Impedimentos:** lista oficial de medidas predefinidas por confirmar; diferenças em relação a `docs/modelo-dados.md` por validar com a equipa.

### Contribuição e revisão de código
| Contribuição | Revisão de código feita |
|---|---|
| PR #14 – Implementar Base de Dados (issue #10) | A registar quando houver PR de um colega |