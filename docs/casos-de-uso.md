# Casos de Uso — Caderneta Digital do Coordenador de Turno

## 1. Introdução

Este documento descreve as interacções previstas entre os utilizadores e a Caderneta Digital do Coordenador de Turno. Cada caso de uso representa um objectivo que um actor pretende alcançar através do sistema.

**Nota sobre o estado do projecto:** os casos abaixo descrevem o comportamento pretendido. O protótipo actual é demonstrativo e não implementa ainda todas as operações nem autenticação real.

## 2. Actores

- **Coordenador de turno:** actor principal. Consulta e gere informação sobre alunos e ocorrências.
- **Utilizador autorizado:** pessoa com credenciais válidas para aceder ao sistema. Os perfis concretos e as permissões devem ser confirmados.

## 3. Casos de uso

### UC01 — Iniciar sessão

- **Actor:** Utilizador autorizado.
- **Objectivo:** Aceder às funcionalidades permitidas do sistema.
- **Pré-condição:** O utilizador possui uma conta activa.
- **Fluxo principal:**
  1. O utilizador abre a página de autenticação.
  2. Introduz as suas credenciais.
  3. O sistema valida as credenciais.
  4. O sistema inicia a sessão e apresenta a área correspondente ao utilizador.
- **Fluxo alternativo:** Se as credenciais forem inválidas, o sistema apresenta uma mensagem e não permite o acesso.
- **Pós-condição:** O utilizador fica autenticado.

### UC02 — Consultar alunos

- **Actor:** Coordenador de turno.
- **Objectivo:** Visualizar os alunos registados.
- **Pré-condição:** O coordenador tem acesso ao sistema.
- **Fluxo principal:**
  1. O coordenador abre a secção de alunos.
  2. O sistema apresenta a lista de alunos.
  3. O coordenador selecciona um aluno, se pretender consultar os seus detalhes.
  4. O sistema apresenta a informação disponível.
- **Pós-condição:** A informação do aluno é apresentada, sem ser alterada.

### UC03 — Registar aluno

- **Actor:** Coordenador de turno.
- **Objectivo:** Adicionar um aluno à caderneta.
- **Pré-condição:** O coordenador tem permissão para efectuar registos.
- **Fluxo principal:**
  1. O coordenador abre a secção de alunos.
  2. Selecciona a opção de novo registo.
  3. Preenche os campos solicitados.
  4. Confirma o registo.
  5. O sistema valida e guarda os dados.
  6. O sistema apresenta uma confirmação.
- **Fluxo alternativo:** Se faltarem dados obrigatórios ou existirem dados inválidos, o sistema indica o que deve ser corrigido.
- **Pós-condição:** O aluno fica registado.

### UC04 — Registar ocorrência

- **Actor:** Coordenador de turno.
- **Objectivo:** Registar uma ocorrência relacionada com um ou mais alunos.
- **Pré-condição:** O coordenador tem permissão para registar ocorrências e os alunos envolvidos estão identificados.
- **Fluxo principal:**
  1. O coordenador abre a secção de ocorrências.
  2. Selecciona a opção de novo registo.
  3. Preenche a informação da ocorrência.
  4. Identifica o aluno ou os alunos envolvidos, conforme as regras definidas.
  5. Regista a medida aplicada, caso exista e seja aplicável.
  6. Confirma o registo.
  7. O sistema valida e guarda a informação.
  8. O sistema apresenta uma confirmação.
- **Fluxo alternativo:** Se existirem campos obrigatórios por preencher ou referências inválidas, o sistema solicita a correcção.
- **Pós-condição:** A ocorrência fica registada e associada aos alunos indicados.

### UC05 — Consultar ocorrências

- **Actor:** Coordenador de turno.
- **Objectivo:** Consultar os registos de ocorrências.
- **Pré-condição:** O coordenador tem acesso à secção de ocorrências.
- **Fluxo principal:**
  1. O coordenador abre a secção de ocorrências.
  2. O sistema apresenta os registos disponíveis.
  3. O coordenador selecciona uma ocorrência.
  4. O sistema apresenta os respectivos detalhes.
- **Pós-condição:** Os detalhes da ocorrência são apresentados, sem alteração dos dados.

### UC06 — Consultar histórico de um aluno

- **Actor:** Coordenador de turno.
- **Objectivo:** Visualizar as ocorrências associadas a um aluno.
- **Pré-condição:** O aluno está registado.
- **Fluxo principal:**
  1. O coordenador procura e selecciona um aluno.
  2. Escolhe a opção de consultar histórico.
  3. O sistema procura as ocorrências associadas ao aluno.
  4. O sistema apresenta o histórico encontrado.
- **Fluxo alternativo:** Se não existirem ocorrências associadas, o sistema informa que não há registos.
- **Pós-condição:** O histórico do aluno é apresentado.

## 4. Relação com os requisitos

Os casos de uso UC01 a UC06 detalham, respectivamente, os requisitos de autenticação, consulta e gestão de alunos, registo e consulta de ocorrências e consulta do histórico. A correspondência exacta deve ser revista sempre que os requisitos forem alterados.

## 5. Pontos a validar

- Confirmar se existem outros actores, por exemplo professores ou administradores.
- Confirmar se uma ocorrência pode envolver vários alunos.
- Definir os dados obrigatórios de uma ocorrência.
- Definir se a medida aplicada é obrigatória, opcional ou pode haver várias medidas.
- Confirmar quais os actores autorizados a criar, editar, consultar ou eliminar registos.

## 6. Critério de actualização

Actualizar este documento quando forem acrescentadas ou alteradas interacções, actores, permissões ou fluxos de utilização. Uma alteração apenas visual, sem impacto na interacção, não exige necessariamente a sua actualização.
