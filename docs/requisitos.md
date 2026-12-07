# Requisitos — Caderneta Digital do Coordenador de Turno

## 1. Objectivo

Este documento identifica os requisitos funcionais e não funcionais da Caderneta Digital do Coordenador de Turno. Serve de referência para orientar o desenvolvimento do sistema e verificar se a solução responde às necessidades identificadas.

O sistema pretende digitalizar a gestão de alunos, queixas submetidas pelos professores e ocorrências formalizadas pelo coordenador de turno, permitindo centralizar os registos e facilitar o acompanhamento das situações disciplinares.

**Nota sobre o estado do projecto:** o protótipo existente é demonstrativo. Utiliza dados fictícios, não possui autenticação real e os novos registos não ficam guardados depois de actualizar a página. Os requisitos abaixo descrevem o comportamento pretendido para a solução, não funcionalidades que já estejam necessariamente implementadas.

## 2. Actores e âmbito

O sistema considera dois perfis principais:

- **Professor:** utilizador responsável por submeter queixas relacionadas com incidentes envolvendo alunos e acompanhar o estado das queixas submetidas. Pode também consultar os alunos e as ocorrências resultantes das suas próprias queixas.
- **Coordenador de turno:** responsável por gerir os dados dos alunos, avaliar as queixas submetidas pelos professores, formalizar ocorrências, definir medidas disciplinares e supervisionar os registos existentes.

As funcionalidades disponíveis devem respeitar as permissões associadas a cada perfil.

## 3. Requisitos funcionais

### 3.1. Autenticação e controlo de acesso

| Código | Requisito |
|---|---|
| RF01 | O sistema deve permitir que professores e coordenadores de turno iniciem e terminem sessão. |
| RF02 | O sistema deve controlar o acesso às funcionalidades de acordo com o perfil do utilizador autenticado. |

### 3.2. Gestão de alunos

| Código | Requisito |
|---|---|
| RF03 | O sistema deve permitir consultar a lista de alunos registados. |
| RF04 | O sistema deve permitir consultar os dados individuais de um aluno. |
| RF05 | O sistema deve permitir ao coordenador de turno registar novos alunos. |
| RF06 | O sistema deve permitir ao coordenador de turno actualizar os dados dos alunos. |
| RF07 | O sistema deve permitir ao coordenador de turno eliminar alunos, preservando o histórico de queixas e ocorrências associadas. |

### 3.3. Gestão de queixas

| Código | Requisito |
|---|---|
| RF08 | O sistema deve permitir que os professores submetam queixas relacionadas com incidentes envolvendo um ou mais alunos. |
| RF09 | O sistema deve permitir registar a data do incidente, a descrição, o local e os alunos envolvidos numa queixa. |
| RF10 | O sistema deve identificar automaticamente o professor responsável pela submissão da queixa, com base na sessão autenticada. |
| RF11 | O sistema deve permitir ao coordenador de turno consultar todas as queixas submetidas. |
| RF12 | O sistema deve permitir ao coordenador de turno avaliar as queixas submetidas. |
| RF13 | O sistema deve permitir ao coordenador de turno aceitar ou rejeitar uma queixa. |
| RF14 | O sistema deve exigir uma justificação sempre que uma queixa for rejeitada. |
| RF15 | O sistema deve permitir ao professor consultar o estado das queixas que submeteu. |
| RF16 | O sistema deve disponibilizar ao professor a justificação apresentada pelo coordenador quando uma queixa for rejeitada. |

As queixas devem possuir os seguintes estados:

- **Pendente:** aguarda avaliação do coordenador.
- **Aceite:** foi aceite pelo coordenador.
- **Rejeitada:** não foi aceite pelo coordenador.

### 3.4. Gestão de ocorrências

| Código | Requisito |
|---|---|
| RF17 | O sistema deve permitir ao coordenador de turno formalizar uma ocorrência a partir de uma queixa aceite. |
| RF18 | O sistema deve permitir ao coordenador complementar ou corrigir as informações necessárias durante a formalização da ocorrência. |
| RF19 | O sistema deve permitir associar uma ocorrência a um ou mais alunos envolvidos. |
| RF20 | O sistema deve permitir associar a ocorrência à queixa que lhe deu origem. |
| RF21 | O sistema deve permitir ao coordenador consultar todas as ocorrências formalizadas. |
| RF22 | O sistema deve permitir ao professor consultar as ocorrências resultantes das suas próprias queixas. |
| RF23 | O sistema deve permitir ao coordenador actualizar os dados de uma ocorrência formalizada. |
| RF24 | O sistema deve permitir ao coordenador anular uma ocorrência, exigindo uma justificação obrigatória. |
| RF25 | O sistema deve preservar os registos das ocorrências anuladas, mantendo o respectivo histórico. |
| RF26 | O sistema deve permitir consultar o histórico de ocorrências associado a um aluno. |

### 3.5. Gestão de medidas disciplinares

| Código | Requisito |
|---|---|
| RF27 | O sistema deve disponibilizar uma lista de medidas disciplinares predefinidas para associação às ocorrências. |
| RF28 | O sistema deve permitir ao coordenador seleccionar uma ou mais medidas da lista disponibilizada. |
| RF29 | O sistema deve permitir ao coordenador descrever uma medida personalizada quando esta não constar na lista predefinida. |
| RF30 | O sistema deve permitir ao coordenador acrescentar observações ou explicações complementares às medidas seleccionadas. |
| RF31 | O sistema deve permitir formalizar uma ocorrência sem a aplicação de qualquer medida disciplinar. |

## 4. Requisitos não funcionais

| Código | Categoria | Requisito |
|---|---|---|
| RNF01 | Segurança | O acesso às funcionalidades de gestão deve ser reservado a utilizadores autenticados e autorizados. |
| RNF02 | Privacidade | Os dados dos alunos, queixas e ocorrências devem ser consultados apenas por utilizadores com permissões adequadas. |
| RNF03 | Usabilidade | A interface deve apresentar informações organizadas e permitir realizar as operações de forma clara e intuitiva. |
| RNF04 | Integridade | O sistema deve validar os dados obrigatórios e evitar associações inválidas entre alunos, queixas e ocorrências. |
| RNF05 | Persistência | Os registos confirmados devem permanecer disponíveis depois de terminar a sessão ou reiniciar a aplicação. |
| RNF06 | Compatibilidade | A aplicação deve funcionar nos navegadores modernos definidos como alvo do projecto. |
| RNF07 | Manutenibilidade | O código deve estar organizado de forma modular, facilitando correcções, manutenção e futuras alterações. |
| RNF08 | Rastreabilidade | O sistema deve permitir identificar os utilizadores responsáveis pela submissão e avaliação das queixas e pela formalização e anulação das ocorrências. |

## 5. Regras de negócio

As seguintes regras definem o funcionamento esperado do sistema:

**RN01 — Submissão de queixas:** apenas os professores podem submeter queixas através do sistema.

**RN02 — Avaliação de queixas:** todas as queixas submetidas devem ser avaliadas pelo coordenador de turno antes de serem formalizadas como ocorrências.

**RN03 — Rejeição de queixas:** uma queixa rejeitada deve possuir uma justificação, que ficará disponível para consulta pelo professor responsável pela submissão.

**RN04 — Formalização de ocorrências:** apenas o coordenador de turno pode formalizar ocorrências a partir de queixas aceites.

**RN05 — Medidas disciplinares:** a aplicação de uma medida disciplinar não é obrigatória. A decisão cabe ao coordenador de turno, de acordo com a situação avaliada.

**RN06 — Edição de ocorrências:** apenas o coordenador de turno pode actualizar ocorrências já formalizadas.

**RN07 — Anulação de ocorrências:** apenas o coordenador de turno pode anular ocorrências, sendo obrigatória a apresentação de uma justificação.

**RN08 — Histórico:** a anulação de uma ocorrência ou a eliminação de um aluno não deve apagar definitivamente os registos históricos associados.

**RN09 — Consulta de ocorrências:** os professores apenas podem consultar as ocorrências resultantes das queixas que submeteram. O coordenador de turno pode consultar todas as ocorrências.

**RN10 — Gestão de alunos:** apenas o coordenador de turno pode registar, actualizar ou eliminar alunos. Ambos os perfis podem consultar os alunos registados.

## 6. Pontos ainda sujeitos a confirmação

Os seguintes aspectos deverão ser esclarecidos pela equipa ou pelo responsável pelo projecto antes de serem tratados como regras definitivas:

- Se os professores podem editar ou cancelar as suas queixas enquanto estas ainda estiverem pendentes.
- Se o coordenador pode devolver uma queixa ao professor para esclarecimentos, em vez de a aceitar ou rejeitar imediatamente.
- Quais serão as medidas disciplinares oficialmente disponibilizadas na lista predefinida.
- Quais serão os campos e identificadores obrigatórios no registo de um aluno.
- Quais serão os critérios específicos de pesquisa e filtragem de alunos, queixas e ocorrências.
- Se a ocorrência formalizada deve preservar integralmente a descrição original da queixa, mantendo as alterações e informações acrescentadas pelo coordenador separadas.

## 7. Critério de actualização

Este documento deve ser actualizado sempre que forem adicionadas, alteradas ou removidas funcionalidades, quando forem identificadas novas necessidades ou quando uma regra de negócio for modificada.

As alterações devem ser reflectidas nos documentos relacionados, nomeadamente nos casos de uso, no modelo de dados e na documentação da arquitectura, sempre que tenham impacto sobre os mesmos.

Não é necessário alterar os requisitos em Sprints nas quais não ocorram mudanças funcionais ou de negócio.