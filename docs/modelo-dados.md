# Modelo de Dados — Caderneta Digital do Coordenador de Turno

## 1. Objectivo

Este documento apresenta o modelo lógico de dados proposto para a Caderneta Digital do Coordenador de Turno. Identifica as principais entidades, os seus atributos e as relações entre elas.

**Nota sobre o estado do projecto:** este é um modelo conceptual inicial para orientar a implementação. Não representa necessariamente a estrutura de uma base de dados já criada. Os atributos e as regras assinalados como dependentes de validação devem ser confirmados pela equipa.

## 2. Entidades

### 2.1 Utilizador

Representa uma pessoa autorizada a aceder ao sistema.

| Atributo | Descrição |
|---|---|
| id_utilizador | Identificador único do utilizador. |
| nome | Nome do utilizador. |
| email | Endereço de email usado para identificação. |
| palavra_passe | Credencial armazenada de forma segura (nunca em texto simples). |
| perfil | Perfil ou nível de acesso do utilizador. |

**Nota:** os perfis concretos e a necessidade de vários tipos de utilizador ainda devem ser confirmados.

### 2.2 Aluno

Representa um aluno acompanhado pela caderneta.

| Atributo | Descrição |
|---|---|
| id_aluno | Identificador único do aluno. |
| nome | Nome do aluno. |
| numero_matricula | Número ou código de matrícula, se aplicável. |
| turma | Referência à turma do aluno, caso a gestão de turmas faça parte do âmbito. |

Os dados pessoais adicionais devem ser limitados ao que for realmente necessário para o funcionamento do sistema.

### 2.3 Turma

Representa uma turma à qual os alunos podem estar associados.

| Atributo | Descrição |
|---|---|
| id_turma | Identificador único da turma. |
| designacao | Nome ou código da turma. |
| ano_lectivo | Ano lectivo correspondente, se aplicável. |

**Nota:** confirmar se a gestão de turmas será feita dentro da aplicação ou se a informação será apenas consultada/importada.

### 2.4 Ocorrência

Representa um acontecimento que deve ficar registado na caderneta.

| Atributo | Descrição |
|---|---|
| id_ocorrencia | Identificador único da ocorrência. |
| data_hora | Data e hora em que ocorreu ou foi registada, conforme a regra definida. |
| descricao | Descrição do acontecimento. |
| estado | Estado do registo, caso sejam definidos estados. |
| id_utilizador | Referência ao utilizador que registou a ocorrência. |

Os campos definitivos devem ser definidos de acordo com as informações que a equipa considera necessárias no registo.

### 2.5 Aluno_Ocorrencia

Entidade associativa proposta para representar a relação entre alunos e ocorrências, caso uma ocorrência possa envolver vários alunos.

| Atributo | Descrição |
|---|---|
| id_aluno | Referência ao aluno envolvido. |
| id_ocorrencia | Referência à ocorrência. |

A combinação `id_aluno` + `id_ocorrencia` deve ser única. Se a regra do projecto determinar que cada ocorrência só pode envolver um aluno, esta entidade associativa poderá não ser necessária.

### 2.6 Medida

Representa uma medida ou acção associada a uma ocorrência, caso esta informação faça parte do âmbito confirmado.

| Atributo | Descrição |
|---|---|
| id_medida | Identificador único da medida. |
| descricao | Descrição da medida aplicada. |
| id_ocorrencia | Referência à ocorrência associada. |

Se uma ocorrência puder ter várias medidas, esta estrutura permite associar várias medidas à mesma ocorrência. A necessidade desta entidade e os seus atributos devem ser validados.

## 3. Relações entre entidades

| Relação | Cardinalidade proposta | Significado |
|---|---|---|
| Turma — Aluno | 1:N | Uma turma pode ter vários alunos; cada aluno pertence a uma turma, de acordo com a regra a confirmar. |
| Utilizador — Ocorrência | 1:N | Um utilizador pode registar várias ocorrências; cada ocorrência tem um utilizador responsável pelo registo. |
| Aluno — Ocorrência | N:M | Um aluno pode estar associado a várias ocorrências e uma ocorrência pode envolver vários alunos. |
| Ocorrência — Medida | 1:N | Uma ocorrência pode ter nenhuma, uma ou várias medidas, conforme as regras definidas. |

## 4. Representação simplificada

```text
UTILIZADOR
  1
  |
  | regista
  |
  N
OCORRENCIA
  1
  |
  | possui (se aplicável)
  |
  N
MEDIDA

TURMA
  1
  |
  | integra
  |
  N
ALUNO
  N
  |
  | ALUNO_OCORRENCIA
  |
  N
OCORRENCIA
```

## 5. Regras de integridade propostas

- Cada entidade deve possuir um identificador único.
- Uma ocorrência não deve ficar associada a um aluno inexistente.
- Uma ocorrência deve identificar o utilizador responsável pelo registo, se a autenticação e a autoria dos registos fizerem parte da solução.
- Não devem existir associações duplicadas entre o mesmo aluno e a mesma ocorrência.
- Os dados pessoais devem ser recolhidos e armazenados apenas na medida necessária.

## 6. Pontos a validar

- Se a aplicação vai gerir turmas ou apenas alunos.
- Se uma ocorrência pode envolver um ou vários alunos.
- Se as medidas são registadas separadamente ou como parte da própria ocorrência.
- Se é necessário guardar o utilizador responsável por cada registo.
- Quais os campos obrigatórios de cada entidade.
- Se os registos podem ser editados, anulados ou eliminados e como preservar o histórico.

## 7. Critério de actualização

Actualizar o modelo quando forem adicionadas ou removidas entidades, atributos ou relações, ou quando as regras de negócio alterarem a estrutura dos dados. Alterações de interface sem impacto nos dados não exigem necessariamente a sua actualização.
