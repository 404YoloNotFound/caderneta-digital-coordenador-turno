# Requisitos — Caderneta Digital do Coordenador de Turno

## 1. Objectivo

Este documento identifica os requisitos funcionais e não funcionais da Caderneta Digital do Coordenador de Turno. Serve de referência para orientar o desenvolvimento e verificar se a solução responde às necessidades identificadas.

**Nota sobre o estado do projecto:** o protótipo existente é demonstrativo. Utiliza dados fictícios, não possui autenticação real e os novos registos não ficam guardados depois de actualizar a página. Por isso, os requisitos abaixo descrevem o comportamento pretendido para a solução, não funcionalidades que já estejam necessariamente implementadas.

## 2. Actores e âmbito

- **Coordenador de turno:** actor principal considerado nesta versão. Consulta e gere os registos relacionados com alunos e ocorrências.
- **Utilizador autenticado:** designação geral para uma pessoa autorizada a aceder ao sistema. Os perfis e respectivos níveis de permissão ainda devem ser confirmados pela equipa.

## 3. Requisitos funcionais

| Código | Requisito |
|---|---|
| RF01 | O sistema deve permitir que um utilizador autorizado inicie e termine sessão. |
| RF02 | O sistema deve permitir consultar a lista de alunos registados. |
| RF03 | O sistema deve permitir registar um aluno. |
| RF04 | O sistema deve permitir consultar os dados de um aluno. |
| RF05 | O sistema deve permitir actualizar os dados de um aluno. |
| RF06 | O sistema deve permitir consultar as ocorrências registadas. |
| RF07 | O sistema deve permitir registar uma ocorrência, incluindo a informação necessária para a sua identificação e descrição. |
| RF08 | O sistema deve permitir associar uma ocorrência ao aluno ou aos alunos envolvidos. **A confirmar com as regras do projecto.** |
| RF09 | O sistema deve permitir registar a medida ou medidas aplicadas a uma ocorrência. **A confirmar com as regras do projecto.** |
| RF10 | O sistema deve permitir consultar o histórico de ocorrências de um aluno. |
| RF11 | O sistema deve permitir pesquisar ou filtrar registos para facilitar a sua consulta. **A confirmar no âmbito funcional.** |

## 4. Requisitos não funcionais

| Código | Requisito |
|---|---|
| RNF01 — Segurança | O acesso às funcionalidades de gestão deve ser reservado a utilizadores autorizados. |
| RNF02 — Privacidade | Os dados dos alunos e os registos de ocorrências devem ser consultados apenas por pessoas autorizadas. |
| RNF03 — Usabilidade | A interface deve apresentar informação organizada e permitir realizar as operações de forma clara. |
| RNF04 — Integridade | O sistema deve validar os dados obrigatórios e evitar associações inválidas entre alunos e ocorrências. |
| RNF05 — Persistência | Os registos confirmados devem permanecer disponíveis depois de terminar a sessão ou actualizar a página. |
| RNF06 — Compatibilidade | A aplicação deve funcionar nos navegadores modernos definidos como alvo do projecto. |
| RNF07 — Manutenibilidade | O código deve estar organizado de forma a facilitar correcções e futuras alterações. |

## 5. Regras e restrições a confirmar

Os pontos seguintes precisam de ser validados pela equipa e/ou pelo responsável pelo projecto antes de serem tratados como regras definitivas:

- Que perfis de utilizador existirão além do coordenador de turno?
- O coordenador pode criar, editar e eliminar alunos ou apenas consultar alguns dados?
- Uma ocorrência pode envolver mais do que um aluno?
- Que tipos de medidas podem ser registados e quem pode aplicá-las?
- Que campos são obrigatórios no registo de uma ocorrência?
- Existem regras para corrigir ou anular uma ocorrência já registada?

## 6. Critério de actualização

Este documento deve ser actualizado quando forem adicionadas, alteradas ou removidas funcionalidades, quando forem descobertas novas necessidades ou quando uma regra do sistema for modificada. Não precisa de ser alterado em Sprints sem mudanças nos requisitos.
