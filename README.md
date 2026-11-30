<p align="center">
  <img src="assets/transrn.png" alt="Logo TransRN" width="400">
</p>

# TransRN - Transportadora de Cargas

## Sobre o projeto

Esse projeto de software consiste no desenvolvimento de um sistema web para gerenciamento de uma empresa fictícia, **TransRN**, de transporte de cargas entre as cidades de Natal, Mossoró e Caicó, localizadas no estado do Rio Grande do Norte.

A aplicação tem como finalidade auxiliar na gestão das operações da transportadora, abrangendo o gerenciamento de clientes, funcionários, encomendas e veículos, além do controle de coleta, transporte entre unidades e entrega de objetos. O sistema também prevê recursos para cálculo de frete e rastreamento de encomendas.

## Tecnologias utilizadas

As tecnologias escolhidas para o desenvolvimento do projeto são:

| Tecnologia | Aplicação |
|---|---|
| HTML5 | Estruturação das páginas web. |
| CSS3 | Estilização das interfaces. |
| Bootstrap | Desenvolvimento e estilização de componentes visuais responsivos. |
| JavaScript | Implementação de interações na interface. |
| Python | Linguagem utilizada no desenvolvimento do back-end. |
| Django | Framework web para implementação da aplicação e das regras de negócio. |
| SQLite | Banco de dados relacional para armazenamento das informações. |
| Git | Controle de versão do código-fonte. |
| GitHub | Hospedagem do repositório e gerenciamento do projeto. |

## Informações acadêmicas

- **Aluno:** Felipe Anderson de Medeiros Araújo.
- **Orientador:** Profª. Dra. Karliane Medeiros Ovidio Vale.
- **Instituição:** Universidade Federal do Rio Grande do Norte (UFRN).
- **Curso:** Bacharelado em Sistemas de Informação.
- **Disciplina:** Engenharia de Software.

## Instalação e execução

### Pré-requisitos

- Python 3.13
- Git
- pip
- venv

### 1. Clonar o repositório

```bash
git clone https://github.com/xDarkow/transrn.git
cd transrn
```

### 2. Criar o ambiente virtual

```bash
python3 -m venv .venv
```

Ativar no Linux:

```bash
source .venv/bin/activate
```

Ativar no Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o arquivo `.env.example` como referência.

Gere uma chave secreta com o comando:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Insira a chave gerada no arquivo `.env`:

```dotenv
SECRET_KEY='sua_chave_gerada'
```

### 5. Configurar o banco de dados

```bash
python manage.py migrate
```

O banco de dados SQLite será criado automaticamente.

### 6. Executar a aplicação

```bash
python manage.py runserver
```

Acesse a aplicação pelo navegador:

http://127.0.0.1:8000/

Para encerrar o servidor, pressione `Ctrl + C` no terminal.
