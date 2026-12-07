# Arquitectura do Sistema

**Projecto:** Caderneta Digital do Coordenador de Turno

## 1. Introdução

Este documento apresenta a arquitectura definida para a Caderneta Digital do Coordenador de Turno, descrevendo a organização dos principais componentes do sistema e as responsabilidades de cada um.

A aplicação será desenvolvida com uma arquitectura em camadas, procurando manter o código organizado, modular e de fácil manutenção.

## 2. Arquitectura geral

O sistema será dividido em quatro camadas principais:

**Camada de apresentação:** responsável pela interface com os utilizadores, desenvolvida com HTML, CSS e JavaScript.

**Camada de aplicação:** responsável por receber os pedidos enviados pela interface e encaminhá-los para os componentes correspondentes do backend.

**Camada de lógica de negócio:** responsável por implementar as regras e operações do sistema, como a avaliação de queixas e a formalização de ocorrências.

**Camada de acesso aos dados:** responsável pela comunicação com a base de dados, permitindo guardar, consultar e actualizar os registos.

## 3. Componentes do sistema

O sistema será constituído por três componentes principais:

**Frontend**

Desenvolvido com HTML, CSS e JavaScript. Será responsável pela apresentação das funcionalidades e pela interacção com os professores e coordenadores de turno.

**Backend**

Desenvolvido em Python com o framework Flask. Será responsável pelo processamento dos pedidos, controlo de acesso e execução da lógica de negócio.

O backend será organizado em:

- **Routes:** recebem os pedidos e encaminham-nos para os serviços.
- **Services:** implementam as regras e operações do sistema.
- **Models:** representam as entidades e os dados utilizados pela aplicação.

**Base de dados**

Será utilizado SQLite para armazenar os dados da aplicação, incluindo utilizadores, alunos, queixas, ocorrências e medidas disciplinares.

## 4. Comunicação entre os componentes

A comunicação entre os componentes seguirá o seguinte fluxo:

1. O utilizador realiza uma operação através do frontend.
2. O frontend envia um pedido ao backend.
3. Uma rota Flask recebe o pedido e encaminha-o para o serviço correspondente.
4. O serviço executa a lógica de negócio e, quando necessário, solicita operações sobre a base de dados.
5. O resultado é devolvido ao frontend para apresentação ao utilizador.

## 5. Estrutura do projecto

A organização inicial do código será a seguinte:

```text
caderneta-digital/
│
├── app/
│   ├── __init__.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── templates/
│   └── static/
│       ├── css/
│       ├── js/
│       └── img/
│
├── instance/
│   └── caderneta.db
│
├── tests/
│
├── config.py
├── requirements.txt
└── run.py
```

As pastas terão as seguintes responsabilidades:

| Pasta ou ficheiro | Responsabilidade |
|---|---|
| `routes/` | Organização das rotas por funcionalidade. |
| `services/` | Implementação da lógica de negócio. |
| `models/` | Definição dos modelos de dados. |
| `templates/` | Armazenamento das páginas HTML. |
| `static/` | Ficheiros CSS, JavaScript e imagens. |
| `instance/` | Armazenamento da base de dados SQLite. |
| `tests/` | Testes automatizados. |
| `config.py` | Configurações da aplicação. |
| `requirements.txt` | Dependências do projecto. |
| `run.py` | Inicialização da aplicação. |

Esta estrutura poderá ser ajustada durante o desenvolvimento, conforme as necessidades identificadas.

## 6. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação do backend. |
| Flask | Desenvolvimento da aplicação web. |
| SQLite | Gestão da base de dados. |
| HTML, CSS e JavaScript | Desenvolvimento do frontend. |
| pytest | Testes automatizados. |
| Git e GitHub | Controlo de versões e colaboração. |

## 7. Considerações finais

A arquitectura apresentada estabelece a organização inicial do sistema e servirá de referência para a implementação do projecto.

A separação dos componentes permite distribuir melhor as responsabilidades, facilitar a manutenção do código e simplificar a implementação de novas funcionalidades.