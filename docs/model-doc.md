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
    cliente: Cliente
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

Cliente "1" -- "0..*" Objeto : envia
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

O diagrama Entidade-Relacionamento apresenta a estrutura relacional preliminar do sistema, elaborada a partir do modelo conceitual.

Para facilitar a visualização dos relacionamentos, o diagrama apresenta apenas as chaves primárias e estrangeiras das tabelas. Os demais atributos, tipos de dados e restrições são detalhados no dicionário de dados.

```mermaid
erDiagram

    Pessoa {
        integer id PK
        integer contato_id FK, UK
        integer endereco_id FK, UK
    }

    Cliente {
        integer id PK
        integer pessoa_id FK, UK
        integer tipo_pessoa_id FK
    }

    Funcionario {
        integer id PK
        integer pessoa_id FK, UK
        integer funcao_id FK
        integer localizacao_id FK
    }

    Usuario {
        integer id PK
        integer funcionario_id FK, UK
    }

    Funcao {
        integer id PK
    }

    Contato {
        integer id PK
    }

    Endereco {
        integer id PK
        integer bairro_id FK
    }

    Cidade {
        integer id PK
    }

    Zona {
        integer id PK
        integer cidade_id FK
    }

    Bairro {
        integer id PK
        integer zona_id FK
    }

    Localizacao {
        integer id PK
        integer cidade_id FK
        integer zona_id FK
        integer bairro_id FK
    }

    TipoPessoa {
        integer id PK
    }

    StatusObjeto {
        integer id PK
    }

    StatusEquipe {
        integer id PK
    }

    StatusPgto {
        integer id PK
    }

    Objeto {
        integer id PK
        integer cliente_id FK
        integer status_id FK
        integer local_coleta_id FK
        integer endereco_coleta_id FK
        integer local_entrega_id FK
        integer endereco_entrega_id FK
        integer pagamento_id FK
    }

    Veiculo {
        integer id PK
        integer tipo_id FK
        integer status_id FK
        integer localizacao_id FK
    }

    TipoVeiculo {
        integer id PK
    }

    Coleta {
        integer id PK
        integer veiculo_id FK
        integer motorista_id FK
        integer ajudante_id FK
        integer endereco_id FK
    }

    Transporte {
        integer id PK
        integer veiculo_id FK
        integer motorista_id FK
        integer ajudante_id FK
        integer origem_id FK
        integer destino_id FK
    }

    Entrega {
        integer id PK
        integer veiculo_id FK
        integer motorista_id FK
        integer ajudante_id FK
        integer endereco_id FK
    }

    ColetaObjeto {
        integer coleta_id PK, FK
        integer objeto_id PK, FK
    }

    TransporteObjeto {
        integer transporte_id PK, FK
        integer objeto_id PK, FK
    }

    EntregaObjeto {
        integer entrega_id PK, FK
        integer objeto_id PK, FK
    }

    Pessoa ||--o| Cliente : possui
    Pessoa ||--o| Funcionario : possui
    Funcionario ||--o| Usuario : possui

    Contato ||--o| Pessoa : associado
    Endereco ||--o| Pessoa : associado

    Funcao ||--o{ Funcionario : classifica
    Localizacao o|--o{ Funcionario : localiza
    TipoPessoa ||--o{ Cliente : classifica

    Cidade ||--o{ Zona : possui
    Zona ||--o{ Bairro : possui
    Bairro ||--o{ Endereco : possui

    Cidade ||--o{ Localizacao : referencia
    Zona o|--o{ Localizacao : referencia
    Bairro o|--o{ Localizacao : referencia

    Cliente ||--o{ Objeto : envia
    StatusObjeto ||--o{ Objeto : classifica
    StatusPgto ||--o{ Objeto : pagamento

    Localizacao ||--o{ Objeto : coleta
    Localizacao ||--o{ Objeto : entrega
    Endereco o|--o{ Objeto : endereco_coleta
    Endereco o|--o{ Objeto : endereco_entrega

    TipoVeiculo ||--o{ Veiculo : classifica
    StatusEquipe ||--o{ Veiculo : disponibilidade
    Localizacao ||--o{ Veiculo : localiza

    Veiculo ||--o{ Coleta : realiza
    Funcionario ||--o{ Coleta : motorista
    Funcionario o|--o{ Coleta : ajudante
    Endereco ||--o{ Coleta : endereco

    Veiculo ||--o{ Transporte : realiza
    Funcionario ||--o{ Transporte : motorista
    Funcionario o|--o{ Transporte : ajudante
    Cidade ||--o{ Transporte : origem
    Cidade ||--o{ Transporte : destino

    Veiculo ||--o{ Entrega : realiza
    Funcionario ||--o{ Entrega : motorista
    Funcionario o|--o{ Entrega : ajudante
    Endereco ||--o{ Entrega : endereco

    Coleta ||--|{ ColetaObjeto : possui
    Objeto ||--o{ ColetaObjeto : participa

    Transporte ||--|{ TransporteObjeto : possui
    Objeto ||--o{ TransporteObjeto : participa

    Entrega ||--|{ EntregaObjeto : possui
    Objeto ||--o{ EntregaObjeto : participa
```

Os relacionamentos de muitos para muitos entre os objetos e as operações logísticas são representados pelas tabelas associativas ColetaObjeto, TransporteObjeto e EntregaObjeto.

Este modelo possui caráter preliminar e representa a estrutura planejada para o sistema completo, não correspondendo integralmente à estrutura implementada no protótipo.


## Dicionário de Dados

O dicionário de dados apresenta a descrição dos dados armazenados nas entidades do sistema, incluindo seus atributos, tipos, tamanhos e restrições. Os tipos e tamanhos apresentados nesta versão são preliminares e poderão ser ajustados durante a implementação.

### Tabela Pessoa

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da pessoa | INTEGER | — | PK / Auto incremento |
| nome | Nome completo | VARCHAR | 150 | Not Null |
| contato_id | Contato associado | INTEGER | — | FK / Unique / Not Null |
| endereco_id | Endereço associado | INTEGER | — | FK / Unique / Not Null |

### Tabela Cliente

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do cliente | INTEGER | — | PK / Auto incremento |
| pessoa_id | Pessoa vinculada | INTEGER | — | FK / Unique / Not Null |
| tipo_pessoa_id | Tipo de pessoa | INTEGER | — | FK / Not Null |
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

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do tipo de pessoa | INTEGER | — | PK / Auto incremento |
| descricao | Descrição do tipo de pessoa | VARCHAR | 100 | Not Null |

### Tabela Localizacao

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da localização | INTEGER | — | PK / Auto incremento |
| cidade_id | Cidade associada | INTEGER | — | FK / Not Null |
| zona_id | Zona associada | INTEGER | — | FK / Nullable |
| bairro_id | Bairro associado | INTEGER | — | FK / Nullable |

### Tabela Coleta

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da operação de coleta | INTEGER | — | PK / Auto incremento |
| status | Status da operação de coleta | VARCHAR | 50 | Not Null |
| veiculo_id | Veículo responsável pela coleta | INTEGER | — | FK / Not Null |
| motorista_id | Motorista responsável pela coleta | INTEGER | — | FK / Not Null |
| ajudante_id | Ajudante responsável pela coleta | INTEGER | — | FK / Nullable |
| codigo | Código de identificação da coleta | VARCHAR | 50 | Unique / Not Null |
| nfe | Nota fiscal associada à operação | VARCHAR | 50 | Nullable |
| endereco_id | Endereço de coleta | INTEGER | — | FK / Not Null |
| peso | Peso total dos objetos | DECIMAL | 10,2 | Not Null |
| volume | Volume total dos objetos | DECIMAL | 10,3 | Not Null |
| quantidade | Quantidade total de volumes | INTEGER | — | Not Null |

### Tabela Transporte

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da operação de transporte | INTEGER | — | PK / Auto incremento |
| status | Status da operação de transporte | VARCHAR | 50 | Not Null |
| veiculo_id | Veículo responsável pelo transporte | INTEGER | — | FK / Not Null |
| motorista_id | Motorista responsável pelo transporte | INTEGER | — | FK / Not Null |
| ajudante_id | Ajudante responsável pelo transporte | INTEGER | — | FK / Nullable |
| origem_id | Cidade de origem | INTEGER | — | FK / Not Null |
| destino_id | Cidade de destino | INTEGER | — | FK / Not Null |
| codigo | Código de identificação do transporte | VARCHAR | 50 | Unique / Not Null |
| nfe | Nota fiscal associada à operação | VARCHAR | 50 | Nullable |
| peso | Peso total dos objetos | DECIMAL | 10,2 | Not Null |
| volume | Volume total dos objetos | DECIMAL | 10,3 | Not Null |
| quantidade | Quantidade total de volumes | INTEGER | — | Not Null |

### Tabela Entrega

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da operação de entrega | INTEGER | — | PK / Auto incremento |
| status | Status da operação de entrega | VARCHAR | 50 | Not Null |
| veiculo_id | Veículo responsável pela entrega | INTEGER | — | FK / Not Null |
| motorista_id | Motorista responsável pela entrega | INTEGER | — | FK / Not Null |
| ajudante_id | Ajudante responsável pela entrega | INTEGER | — | FK / Nullable |
| codigo | Código de identificação da entrega | VARCHAR | 50 | Unique / Not Null |
| endereco_id | Endereço de entrega | INTEGER | — | FK / Not Null |
| destinatario | Nome do destinatário | VARCHAR | 150 | Not Null |
| peso | Peso total dos objetos | DECIMAL | 10,2 | Not Null |
| volume | Volume total dos objetos | DECIMAL | 10,3 | Not Null |
| quantidade | Quantidade total de volumes | INTEGER | — | Not Null |

### Tabelas Associativas

As operações de coleta, transporte e entrega podem envolver múltiplos objetos. Para representar os relacionamentos de muitos para muitos previstos no modelo conceitual, são propostas as seguintes tabelas associativas.

#### Tabela ColetaObjeto

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| coleta_id | Operação de coleta associada | INTEGER | — | PK composta / FK / Not Null |
| objeto_id | Objeto associado à coleta | INTEGER | — | PK composta / FK / Not Null |

#### Tabela TransporteObjeto

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| transporte_id | Operação de transporte associada | INTEGER | — | PK composta / FK / Not Null |
| objeto_id | Objeto associado ao transporte | INTEGER | — | PK composta / FK / Not Null |

#### Tabela EntregaObjeto

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| entrega_id | Operação de entrega associada | INTEGER | — | PK composta / FK / Not Null |
| objeto_id | Objeto associado à entrega | INTEGER | — | PK composta / FK / Not Null |

As tabelas associativas utilizam chaves primárias compostas, impedindo que um mesmo objeto seja associado mais de uma vez à mesma operação.

As estruturas apresentadas neste dicionário de dados correspondem ao planejamento geral do sistema e possuem caráter preliminar, estando sujeitas a alterações em futuras implementações.



## Modelagem do Protótipo — Sprint 04

A modelagem apresentada nesta seção representa a estrutura efetivamente implementada no protótipo da TransRN até a Sprint 04. Diferentemente do modelo conceitual geral do sistema, esta modelagem contempla apenas as entidades necessárias ao gerenciamento de clientes, ao gerenciamento de objetos e ao cálculo de frete.

A implementação foi realizada utilizando o framework Django, com a organização das entidades em duas aplicações denominadas `clientes` e `objetos`.

### Diagrama de Classes do Protótipo

O diagrama de classes apresenta os atributos, os principais métodos e o relacionamento entre as classes Cliente e Objeto implementadas no Django.

```mermaid
classDiagram
direction LR

class Cliente {
    +int id
    +str tipo_pessoa
    +str documento
    +str nome
    +str email
    +bool ativo
    +datetime data_criacao
    +datetime data_atualizacao
    +documento_formatado : str
    +__str__() str
}

class Objeto {
    +int id
    +Decimal peso
    +Decimal altura
    +Decimal largura
    +Decimal comprimento
    +int quantidade
    +str rua_coleta
    +str numero_coleta
    +str complemento_coleta
    +str cep_coleta
    +str cidade_coleta
    +str bairro_coleta
    +str rua_entrega
    +str numero_entrega
    +str complemento_entrega
    +str cep_entrega
    +str cidade_entrega
    +str bairro_entrega
    +str destinatario
    +str telefone_destinatario
    +Decimal valor_frete
    +bool ativo
    +datetime data_criacao
    +datetime data_atualizacao
    +calcular_frete() Decimal
    +save()
    +__str__() str
}

Cliente "1" -- "0..*" Objeto : possui
```

#### Descrição das Classes

| Classe | Descrição |
|---|---|
| Cliente | Representa uma pessoa física ou jurídica cadastrada para utilizar os serviços da transportadora, contendo seus dados de identificação e contato. |
| Objeto | Representa uma postagem associada a um cliente, contendo informações sobre peso, dimensões, quantidade de pacotes, endereços de coleta e entrega, destinatário e valor do frete. |

#### Descrição dos Métodos e Propriedades

| Classe | Método ou Propriedade | Descrição |
|---|---|---|
| Cliente | `__str__()` | Retorna o nome do cliente como representação textual da instância. |
| Cliente | `documento_formatado` | Retorna o CPF ou CNPJ do cliente com a formatação correspondente ao tipo de pessoa. |
| Objeto | `calcular_frete()` | Calcula o valor do frete considerando o volume tarifado, a densidade tarifária, a rota e a taxa fixa de coleta e entrega. |
| Objeto | `save()` | Sobrescreve o método de persistência do Django para calcular o valor do frete antes de salvar o objeto. |
| Objeto | `__str__()` | Retorna uma representação textual contendo o nome do cliente e o identificador do objeto. |

#### Relacionamento entre as Classes

O relacionamento entre Cliente e Objeto possui cardinalidade de um para muitos (1:N). Um cliente pode possuir nenhuma ou várias postagens, enquanto cada objeto deve estar obrigatoriamente associado a um único cliente.

Esse relacionamento é implementado por meio de uma chave estrangeira na classe Objeto, utilizando o comportamento `on_delete=models.PROTECT`, que impede a exclusão física de um cliente enquanto existirem objetos associados a ele.

As duas classes possuem o atributo `ativo`, utilizado para realizar a exclusão lógica dos registros, preservando as informações armazenadas no banco de dados.

### Dicionário de Dados do Protótipo

O dicionário de dados apresentado nesta seção descreve os campos das entidades implementadas até a Sprint 04, considerando os tipos de dados, tamanhos, restrições e validações definidos nos modelos do Django.

#### Tabela clientes_cliente

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador do cliente | INTEGER | — | PK / Auto incremento |
| tipo_pessoa | Tipo de pessoa | VARCHAR | 2 | Not Null / PF ou PJ |
| documento | CPF ou CNPJ do cliente | VARCHAR | 18 | Unique / Not Null / Documento válido |
| nome | Nome do cliente | VARCHAR | 200 | Not Null |
| email | E-mail do cliente | VARCHAR | 254 | Not Null / E-mail válido |
| ativo | Indica se o cadastro está ativo | BOOLEAN | — | Not Null / Default True |
| data_criacao | Data e hora de criação do registro | DATETIME | — | Not Null / Preenchimento automático |
| data_atualizacao | Data e hora da última atualização | DATETIME | — | Not Null / Atualização automática |

#### Tabela objetos_objeto

| Campo | Descrição | Tipo de Dado | Tamanho | Restrições de Domínio |
|---|---|---|---|---|
| id | Identificador da postagem | INTEGER | — | PK / Auto incremento |
| cliente_id | Identificador do cliente associado | INTEGER | — | FK / Not Null / PROTECT |
| peso | Peso unitário do pacote em quilogramas | DECIMAL | 8,2 | Not Null / Mínimo 0,01 |
| altura | Altura unitária do pacote em centímetros | DECIMAL | 8,2 | Not Null / Mínimo 0,01 |
| largura | Largura unitária do pacote em centímetros | DECIMAL | 8,2 | Not Null / Mínimo 0,01 |
| comprimento | Comprimento unitário do pacote em centímetros | DECIMAL | 8,2 | Not Null / Mínimo 0,01 |
| quantidade | Quantidade de pacotes da postagem | INTEGER | — | Not Null / Mínimo 1 |
| rua_coleta | Nome da rua de coleta | VARCHAR | 150 | Not Null |
| numero_coleta | Número do imóvel de coleta | VARCHAR | 20 | Not Null |
| complemento_coleta | Complemento do endereço de coleta | VARCHAR | 100 | Not Null / Permite vazio |
| cep_coleta | CEP do endereço de coleta | VARCHAR | 9 | Not Null / Formato válido |
| cidade_coleta | Cidade de origem da postagem | VARCHAR | 100 | Not Null / Natal, Caico ou Mossoro |
| bairro_coleta | Bairro do endereço de coleta | VARCHAR | 100 | Not Null |
| rua_entrega | Nome da rua de entrega | VARCHAR | 150 | Not Null |
| numero_entrega | Número do imóvel de entrega | VARCHAR | 20 | Not Null |
| complemento_entrega | Complemento do endereço de entrega | VARCHAR | 100 | Not Null / Permite vazio |
| cep_entrega | CEP do endereço de entrega | VARCHAR | 9 | Not Null / Formato válido |
| cidade_entrega | Cidade de destino da postagem | VARCHAR | 100 | Not Null / Natal, Caico ou Mossoro |
| bairro_entrega | Bairro do endereço de entrega | VARCHAR | 100 | Not Null |
| destinatario | Nome do destinatário da postagem | VARCHAR | 150 | Not Null |
| telefone_destinatario | Telefone do destinatário com DDD | VARCHAR | 20 | Not Null / Formato válido |
| valor_frete | Valor calculado do frete em reais | DECIMAL | 10,2 | Not Null / Default 0,00 / Calculado automaticamente |
| ativo | Indica se a postagem está ativa | BOOLEAN | — | Not Null / Default True |
| data_criacao | Data e hora de criação do registro | DATETIME | — | Not Null / Preenchimento automático |
| data_atualizacao | Data e hora da última atualização | DATETIME | — | Not Null / Atualização automática |

#### Observações sobre o Dicionário de Dados

- Os identificadores das tabelas são gerados automaticamente pelo Django.
- O campo `documento` armazena o CPF ou CNPJ sem caracteres de formatação, após a validação realizada pelo formulário de cadastro.
- Os campos `tipo_pessoa` e `documento` não podem ser modificados por meio do formulário de edição de clientes.
- A restrição de unicidade do documento permanece válida mesmo para clientes excluídos logicamente.
- Os campos de complemento dos endereços permitem valores vazios, sem utilizar valores nulos no banco de dados.
- Os valores armazenados nos campos de cidade são Natal, Caico e Mossoro, apresentados na interface como Natal, Caicó e Mossoró.
- O volume real, o volume tarifado, o peso total e a densidade tarifária são calculados durante o processamento do frete, não sendo armazenados em campos específicos no banco de dados.
- O campo `valor_frete` armazena o resultado do cálculo realizado pelo sistema.
- A exclusão lógica é realizada por meio da alteração do campo `ativo` para False, preservando os registros e seus relacionamentos.
- As validações de CPF, CNPJ, e-mail, CEP, telefone, valores mínimos e opções de seleção são realizadas pela aplicação. Nem todas essas restrições são impostas diretamente pelo banco de dados SQLite.
- Os valores padrão e o preenchimento automático das datas são definidos nos modelos do Django.

### Simplificações da Modelagem do Protótipo

Durante o desenvolvimento do protótipo, algumas simplificações foram realizadas em relação ao modelo conceitual originalmente proposto, considerando o escopo de desenvolvimento estabelecido para a disciplina de Engenharia de Software.

A tabela a seguir apresenta as principais diferenças entre a modelagem original e a implementação realizada até a Sprint 04.

| Aspecto | Modelagem Original | Implementação do Protótipo |
|---|---|---|
| Cadastro de clientes | Separação entre as entidades Pessoa e Cliente | Dados cadastrais centralizados na entidade Cliente |
| Identificação do cliente | Campos distintos para CPF e CNPJ | Campo único denominado documento, associado ao tipo de pessoa |
| Tipo de pessoa | Entidade TipoPessoa | Campo com opções predefinidas PF e PJ |
| Contato | Entidade Contato | E-mail armazenado diretamente na entidade Cliente e telefone do destinatário na entidade Objeto |
| Endereços | Entidades Endereco, Bairro, Zona, Cidade e Localizacao | Campos de endereço de coleta e entrega armazenados diretamente na entidade Objeto |
| Cidades atendidas | Entidade Cidade | Opções predefinidas para Natal, Caicó e Mossoró |
| Volume dos objetos | Atributo específico na entidade Objeto | Calculado durante o processamento do frete |
| Identificação das postagens | Identificador do tipo string | Identificador inteiro gerado automaticamente pelo Django |
| Status das postagens | Entidade StatusObjeto | Controle de registros ativos e inativos, sem gerenciamento de status logístico |
| Pagamentos | Entidade StatusPgto | Não implementado |
| Rastreamento | Atributo de rastreamento na entidade Objeto | Não implementado |
| Funcionários e usuários | Entidades Funcionario, Funcao e Usuario | Não implementado |
| Gerenciamento de veículos | Entidades Veiculo, TipoVeiculo e StatusEquipe | Não implementado |
| Operações logísticas | Entidades Coleta, Transporte e Entrega | Não implementado |

Além das simplificações apresentadas, foram adotadas algumas regras específicas para o funcionamento do protótipo:

- Exclusão lógica de clientes e objetos, preservando os registros no banco de dados.
- Manutenção da associação entre clientes e objetos, mesmo após a exclusão lógica do cliente.
- Impedimento do cadastro de novas postagens para clientes inativos.
- Impedimento da edição de postagens associadas a clientes inativos, mantendo a possibilidade de consulta e exclusão dessas postagens.
- Preservação da unicidade do CPF ou CNPJ, independentemente da situação cadastral do cliente.
- Impedimento da alteração do tipo de pessoa e do documento de identificação após o cadastro do cliente.
- Cálculo automático do valor do frete durante o cadastro e a edição das postagens.

As entidades e funcionalidades não implementadas permanecem previstas na modelagem geral do sistema, podendo ser consideradas em incrementos futuros.

Dessa forma, o modelo conceitual original representa a visão geral do sistema proposto, enquanto a modelagem do protótipo representa o incremento efetivamente desenvolvido até a Sprint 04.
