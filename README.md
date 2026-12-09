<p align="center">
  <img src="assets/transrn.png" alt="Logo TransRN" width="400">
</p>

# TransRN - Transportadora de Cargas

## Informações acadêmicas

- **Aluno:** Felipe Anderson de Medeiros Araújo.
- **Orientador:** Profª. Dra. Karliane Medeiros Ovidio Vale.
- **Instituição:** Universidade Federal do Rio Grande do Norte (UFRN).
- **Curso:** Bacharelado em Sistemas de Informação.
- **Disciplina:** Engenharia de Software I.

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

## Documentação do projeto

A documentação apresenta o planejamento geral do sistema e a modelagem do protótipo desenvolvido até a Sprint 04.

- [Documento de Visão](docs/vision-doc.md)
- [Documento de Modelos](docs/model-doc.md)


## Funcionalidades implementadas

A versão atual do sistema contempla as funcionalidades desenvolvidas até a Sprint 04, concentrando-se no gerenciamento de clientes, no gerenciamento de postagens e no cálculo de frete.

### Gerenciamento de clientes

- Cadastro de clientes Pessoa Física e Pessoa Jurídica.
- Validação e formatação de CPF e CNPJ.
- Pesquisa de clientes por nome ou CPF/CNPJ.
- Consulta dos dados cadastrais do cliente.
- Edição dos dados cadastrais, mantendo o CPF/CNPJ e o tipo de pessoa inalterados.
- Exclusão lógica de clientes, preservando seus registros no banco de dados.
- Consulta das postagens ativas associadas ao cliente.

### Gerenciamento de postagens

- Cadastro de postagens vinculadas a clientes previamente cadastrados.
- Registro das características físicas dos objetos, incluindo peso, dimensões e quantidade de pacotes.
- Registro dos endereços de coleta e entrega.
- Registro dos dados do destinatário.
- Pesquisa de postagens pelo identificador do pedido.
- Consulta detalhada dos dados da postagem e do cliente associado.
- Identificação da situação cadastral do cliente (ativo ou inativo).
- Edição de postagens vinculadas a clientes ativos.
- Exclusão lógica de postagens, preservando seus registros no banco de dados.
- Cálculo automático do valor do frete.

### Regras de negócio

- As operações de transporte estão restritas às cidades de Natal, Mossoró e Caicó.
- Cada postagem está vinculada a um único cliente, que pode possuir diversas postagens.
- Apenas clientes ativos podem receber novas postagens.
- A exclusão lógica de um cliente não implica a exclusão de suas postagens.
- As postagens ativas de clientes inativos permanecem disponíveis para consulta e exclusão, mas não podem ser editadas.
- Clientes inativos não são apresentados nos resultados de pesquisa de clientes.
- Postagens inativas não são apresentadas nos resultados de pesquisa nem na listagem de postagens do cliente.

## Cálculo do frete

O valor do frete é calculado considerando o volume tarifado, a rota de transporte, a densidade tarifária da carga e a taxa fixa de coleta e entrega.

### Tarifas de transporte

| Tipo de transporte | Tarifa |
|---|---:|
| Coleta e entrega na mesma cidade | R$ 10,00/m³ |
| Coleta e entrega em cidades diferentes | R$ 50,00/m³ |

O volume total da carga é calculado a partir das dimensões dos objetos e da quantidade de pacotes. O volume tarifado corresponde ao volume total arredondado para cima, considerando o mínimo de 1 m³.

### Adicional por densidade tarifária

A densidade tarifária é calculada dividindo o peso total da carga pelo volume tarifado.

| Densidade tarifária | Adicional sobre o valor do transporte |
|---|---:|
| Até 50 kg/m³ | 0% |
| Acima de 50 até 80 kg/m³ | 20% |
| Acima de 80 kg/m³ | 50% |

Além do valor do transporte e do eventual adicional por densidade tarifária, é aplicada uma taxa fixa de R$ 20,00 por postagem, referente aos serviços de coleta e entrega.

O cálculo é realizado dinamicamente na interface e validado pelo cálculo executado no back-end, responsável por determinar o valor do frete armazenado no banco de dados.

## Limitações da versão atual

O sistema encontra-se em desenvolvimento e possui caráter acadêmico, sendo um protótipo funcional das operações da transportadora.

As seguintes funcionalidades ainda não foram implementadas:

- Autenticação e controle de acesso de usuários.
- Gerenciamento de funcionários e veículos.
- Gerenciamento das operações de coleta, transporte entre unidades e entrega.
- Gerenciamento de pagamentos.
- Controle dos status logísticos das encomendas.
- Rastreamento de encomendas.
- Reativação de clientes e postagens excluídos logicamente.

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
