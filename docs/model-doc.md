# Documento de Modelos — TransRN

Neste documento são apresentados os modelos do sistema TransRN, incluindo o modelo conceitual (UML), o modelo de dados (Entidade-Relacionamento), a descrição das entidades e o dicionário de dados. Os modelos representam a estrutura das informações utilizadas no gerenciamento de clientes, funcionários, objetos, veículos e operações logísticas da transportadora.

A modelagem foi realizada utilizando **Mermaid**, permitindo a representação dos diagramas diretamente em arquivos Markdown e sua visualização em plataformas que oferecem suporte à ferramenta, como o GitHub.

## Modelo Conceitual

### Diagrama de Classes usando Mermaid

O diagrama de classes apresenta as principais entidades do sistema TransRN, seus atributos e os relacionamentos existentes entre elas. A modelagem considera a reutilização de informações comuns por meio da entidade Pessoa, além das entidades responsáveis pelas operações de coleta, transporte entre unidades e entrega.

```mermaid
classDiagram
direction TB

class Pessoa {
    nome: string
    endereco: Endereco
    contato: Contato
}

class Cliente {
    tipo_pessoa: TipoPessoa
    cpf: string
    cnpj: string
}

class Funcionario {
    salario_base: decimal
    funcao: Funcao
    localizacao_atual: Localizacao
}

class Usuario {
    username: string
    email: string
    ativo: boolean
}

class Funcao {
    idfuncao: int
    descricao: string
}

class Contato {
    celular: string
    comercial: string
    email: string
}

class Endereco {
    cep: string
    bairro: string
    rua: string
    numero: string
    complemento: string
}

class Cidade {
    idcidade: int
    descricao: string
}

class Zona {
    idzona: int
    descricao: string
}

class Bairro {
    idbairro: int
    descricao: string
}

class Localizacao {
    cidade: Cidade
    zona: Zona
    bairro: Bairro
}

class TipoPessoa {
    id: int
    descricao: string
}

class StatusObjeto {
    id: int
    descricao: string
}

class StatusEquipe {
    id: int
    descricao: string
}

class StatusPgto {
    id: int
    descricao: string
}

class Objeto {
    id: string
    cliente: Pessoa
    nfe: string
    altura: float
    largura: float
    comprimento: float
    volume: float
    peso: float
    status: StatusObjeto
    local_coleta: Localizacao
    complemento_coleta: Endereco
    local_entrega: Localizacao
    complemento_entrega: Endereco
    valor: float
    destinatario: string
    quantidade: int
    pagamento: StatusPgto
    rastreio: string
}

class Veiculo {
    placa: string
    modelo: string
    ano: int
    tipo: TipoVeiculo
    status: StatusEquipe
    localizacao_atual: Localizacao
    altura: float
    comprimento: float
    largura: float
    peso_maximo: float
    volume: float
}

class TipoVeiculo {
    id: int
    descricao: string
}

class Coleta {
    id: string
    status: string
    veiculo: Veiculo
    motorista: Funcionario
    ajudante: Funcionario
    objetos: Objeto
    codigo: string
    nfe: string
    endereco: Endereco
    peso: float
    volume: float
    quantidade: int
}

class Transporte {
    id: string
    status: string
    veiculo: Veiculo
    motorista: Funcionario
    ajudante: Funcionario
    objetos: Objeto
    origem: Cidade
    destino: Cidade
    codigo: string
    nfe: string
    peso: float
    volume: float
    quantidade: int
}

class Entrega {
    id: string
    status: string
    veiculo: Veiculo
    motorista: Funcionario
    ajudante: Funcionario
    objetos: Objeto
    codigo: string
    endereco: Endereco
    destinatario: string
    peso: float
    volume: float
    quantidade: int
}

Pessoa "1" -- "0..1" Cliente : perfil de cliente
Pessoa "1" -- "0..1" Funcionario : perfil funcional
Funcionario "1" -- "0..1" Usuario : acesso ao sistema
Funcionario "*" -- "1" Funcao : exerce

Pessoa "1" -- "0..*" Objeto : envia
Objeto "*" -- "1" StatusObjeto : possui
Objeto "*" -- "1" StatusPgto : pagamento

Pessoa "1" -- "1" Contato
Pessoa "1" -- "1" Endereco

Endereco "*" -- "1" Bairro
Bairro "*" -- "1" Zona
Zona "*" -- "1" Cidade

Funcionario "*" -- "0..1" Localizacao : trabalha em
Veiculo "*" -- "1" TipoVeiculo
Veiculo "*" -- "1" StatusEquipe
Veiculo "*" -- "1" Localizacao

Coleta "*" -- "1" Veiculo
Coleta "*" -- "1" Funcionario : motorista
Coleta "*" -- "0..1" Funcionario : ajudante
Coleta "*" -- "1..*" Objeto : coleta

Transporte "*" -- "1" Veiculo
Transporte "*" -- "1" Funcionario : motorista
Transporte "*" -- "0..1" Funcionario : ajudante
Transporte "*" -- "1..*" Objeto : transporta
Transporte "*" -- "1" Cidade : origem
Transporte "*" -- "1" Cidade : destino

Entrega "*" -- "1" Veiculo
Entrega "*" -- "1" Funcionario : motorista
Entrega "*" -- "0..1" Funcionario : ajudante
Entrega "*" -- "1..*" Objeto : entrega

Cliente "*" -- "1" TipoPessoa
```

### Descrição das Entidades

| Entidade | Descrição |
|---|---|
| Pessoa | Armazena os dados pessoais comuns, como nome, endereço e contato, permitindo que uma mesma pessoa possua perfil de cliente, funcionário ou ambos. |
| Cliente | Representa uma pessoa cadastrada para utilizar os serviços da transportadora, identificada como pessoa física ou jurídica. |
| Funcionário | Representa os colaboradores da transportadora, contendo informações funcionais, salário base, função e localização de trabalho. |
| Usuario | Representa as credenciais e informações de acesso ao sistema, vinculadas ao funcionário. |
| Funcao | Armazena as funções exercidas pelos funcionários na transportadora. |
| Contato | Armazena os meios de comunicação da pessoa, como celular, telefone comercial e e-mail. |
| Endereco | Armazena os dados de endereço, incluindo CEP, bairro, rua, número e complemento. |
| Cidade | Representa os municípios atendidos ou utilizados nas operações da transportadora. |
| Zona | Representa as zonas ou regiões utilizadas para organização logística dentro de uma cidade. |
| Bairro | Armazena os bairros utilizados na divisão geográfica das operações. |
| Localizacao | Representa uma localização geográfica composta por cidade, zona e bairro. |
| TipoPessoa | Identifica a categoria do cliente, como pessoa física ou jurídica. |
| StatusObjeto | Define os estados possíveis de um objeto durante o processo logístico. |
| StatusEquipe | Representa os estados de disponibilidade dos veículos ou recursos operacionais. |
| StatusPgto | Representa as situações de pagamento relacionadas ao frete do objeto. |
| Objeto | Representa uma encomenda transportada, contendo informações de identificação, dimensões, peso, volume, origem, destino, valor e rastreamento. |
| Veiculo | Armazena as informações dos veículos da transportadora, incluindo identificação, tipo, dimensões, capacidade e localização. |
| TipoVeiculo | Define as categorias de veículos disponíveis para as operações da transportadora. |
| Coleta | Representa uma operação de coleta de objetos, associando veículo, motorista, ajudante, endereço e objetos a serem recolhidos. |
| Transporte | Representa a movimentação de objetos entre unidades da transportadora, incluindo cidades de origem e destino, veículo e equipe responsável. |
| Entrega | Representa uma operação de entrega de objetos ao destinatário, contendo veículo, equipe, endereço e objetos associados. |

## Modelo de Dados (Entidade-Relacionamento)

O modelo Entidade-Relacionamento representa a organização dos dados que serão armazenados no banco de dados do TransRN, destacando as entidades, seus atributos e os relacionamentos entre elas.

O modelo de dados deverá refletir a estrutura necessária para o gerenciamento das operações da transportadora, permitindo relacionar clientes, funcionários, objetos, veículos e operações logísticas.

### Diagrama Entidade-Relacionamento usando Mermaid

*O diagrama ER será elaborado a partir do modelo conceitual, considerando as chaves primárias, chaves estrangeiras e tabelas associativas necessárias para representar os relacionamentos entre as entidades.*

## Dicionário de Dados

O dicionário de dados apresenta a descrição dos dados armazenados nas entidades do sistema, incluindo seus atributos, tipos, tamanhos e restrições. Os tipos e tamanhos apresentados nesta versão são preliminares e poderão ser ajustados durante a implementação.

### Tabela Pessoa

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da pessoa | INTEGER | — | PK / Auto incremento |
| nome | Nome completo | VARCHAR | 150 | Not Null |
| contato_id | Contato associado | INTEGER | — | FK / Not Null |
| endereco_id | Endereço associado | INTEGER | — | FK / Not Null |

### Tabela Cliente

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do cliente | INTEGER | — | PK / Auto incremento |
| pessoa_id | Pessoa vinculada | INTEGER | — | FK / Unique / Not Null |
| tipo_pessoa | Tipo de pessoa | VARCHAR | 10 | Not Null |
| cpf | CPF do cliente | VARCHAR | 14 | Unique / Nullable |
| cnpj | CNPJ do cliente | VARCHAR | 18 | Unique / Nullable |

### Tabela Funcionario

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do funcionário | INTEGER | — | PK / Auto incremento |
| pessoa_id | Pessoa vinculada | INTEGER | — | FK / Unique / Not Null |
| salario_base | Salário base | DECIMAL | 10,2 | Not Null |
| funcao_id | Função exercida | INTEGER | — | FK / Not Null |
| localizacao_id | Localização de trabalho | INTEGER | — | FK / Nullable |

### Tabela Usuario

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do usuário | INTEGER | — | PK / Auto incremento |
| funcionario_id | Funcionário vinculado | INTEGER | — | FK / Unique |
| username | Nome de usuário | VARCHAR | 150 | Unique / Not Null |
| email | E-mail de acesso | VARCHAR | 254 | Not Null |
| ativo | Indica se o acesso está ativo | BOOLEAN | — | Not Null |

*As credenciais de autenticação, especialmente as senhas, deverão ser gerenciadas pelo mecanismo de autenticação do Django, não armazenadas diretamente como texto na tabela Usuario.*

### Tabela Funcao

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da função | INTEGER | — | PK / Auto incremento |
| descricao | Nome ou descrição da função | VARCHAR | 100 | Not Null |

### Tabela Contato

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do contato | INTEGER | — | PK / Auto incremento |
| celular | Telefone celular | VARCHAR | 20 | Nullable |
| comercial | Telefone comercial | VARCHAR | 20 | Nullable |
| email | E-mail de contato | VARCHAR | 254 | Nullable |

### Tabela Endereco

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do endereço | INTEGER | — | PK / Auto incremento |
| cep | Código postal | VARCHAR | 9 | Not Null |
| bairro_id | Bairro associado | INTEGER | — | FK / Not Null |
| rua | Nome da rua | VARCHAR | 150 | Not Null |
| numero | Número do imóvel | VARCHAR | 20 | Not Null |
| complemento | Complemento do endereço | VARCHAR | 100 | Nullable |

### Tabela Cidade

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da cidade | INTEGER | — | PK / Auto incremento |
| descricao | Nome da cidade | VARCHAR | 100 | Not Null |

### Tabela Zona

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da zona | INTEGER | — | PK / Auto incremento |
| descricao | Nome ou descrição da zona | VARCHAR | 100 | Not Null |
| cidade_id | Cidade associada | INTEGER | — | FK / Not Null |

### Tabela Bairro

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do bairro | INTEGER | — | PK / Auto incremento |
| descricao | Nome do bairro | VARCHAR | 100 | Not Null |
| zona_id | Zona associada | INTEGER | — | FK / Not Null |

### Tabela Objeto

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do objeto | INTEGER | — | PK / Auto incremento |
| cliente_id | Cliente remetente | INTEGER | — | FK / Not Null |
| nfe | Nota fiscal | VARCHAR | 50 | Nullable |
| altura | Altura do objeto | DECIMAL | 8,2 | Not Null |
| largura | Largura do objeto | DECIMAL | 8,2 | Not Null |
| comprimento | Comprimento do objeto | DECIMAL | 8,2 | Not Null |
| volume | Volume calculado | DECIMAL | 10,3 | Not Null |
| peso | Peso do objeto | DECIMAL | 10,2 | Not Null |
| status_id | Status atual do objeto | INTEGER | — | FK / Not Null |
| local_coleta_id | Local de coleta | INTEGER | — | FK / Not Null |
| endereco_coleta_id | Complemento do endereço de coleta | INTEGER | — | FK / Nullable |
| local_entrega_id | Local de entrega | INTEGER | — | FK / Not Null |
| endereco_entrega_id | Complemento do endereço de entrega | INTEGER | — | FK / Nullable |
| valor | Valor do frete | DECIMAL | 10,2 | Not Null |
| destinatario | Nome do destinatário | VARCHAR | 150 | Not Null |
| quantidade | Quantidade de volumes | INTEGER | — | Not Null |
| pagamento_id | Status do pagamento | INTEGER | — | FK / Not Null |
| rastreio | Código de rastreamento | VARCHAR | 50 | Unique / Not Null |

### Tabela Veiculo

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do veículo | INTEGER | — | PK / Auto incremento |
| placa | Placa do veículo | VARCHAR | 10 | Unique / Not Null |
| modelo | Modelo do veículo | VARCHAR | 100 | Not Null |
| ano | Ano de fabricação | INTEGER | — | Not Null |
| tipo_id | Tipo de veículo | INTEGER | — | FK / Not Null |
| status_id | Status de disponibilidade | INTEGER | — | FK / Not Null |
| localizacao_id | Localização atual | INTEGER | — | FK / Not Null |
| altura | Altura do veículo | DECIMAL | 8,2 | Nullable |
| comprimento | Comprimento do veículo | DECIMAL | 8,2 | Nullable |
| largura | Largura do veículo | DECIMAL | 8,2 | Nullable |
| peso_maximo | Capacidade máxima de peso | DECIMAL | 10,2 | Not Null |
| volume | Capacidade volumétrica | DECIMAL | 10,3 | Not Null |

### Tabela TipoVeiculo

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do tipo | INTEGER | — | PK / Auto incremento |
| descricao | Descrição do tipo de veículo | VARCHAR | 100 | Not Null |

### Tabela StatusObjeto

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do status | INTEGER | — | PK / Auto incremento |
| descricao | Descrição do status | VARCHAR | 100 | Not Null |

### Tabela StatusEquipe

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do status | INTEGER | — | PK / Auto incremento |
| descricao | Descrição do status | VARCHAR | 100 | Not Null |

### Tabela StatusPgto

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do status de pagamento | INTEGER | — | PK / Auto incremento |
| descricao | Descrição do status de pagamento | VARCHAR | 100 | Not Null |

### Tabela TipoPessoa

| Campo | Descrição | Tipo de Dado |
