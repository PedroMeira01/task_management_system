# Sistema de Gerenciamento de Tarefas
Sistema profissional de gerenciamento de tarefas desenvolvido em Python com arquitetura limpa e práticas modernas de desenvolvimento.Sistema profissional de gerenciamento de tarefas desenvolvido em Python com arquitetura limpa e práticas modernas de desenvolvimento.

## Descrição

Sistema completo para gerenciar tarefas com interface de terminal interativa, persistência de dados JSON e funcionalidades avançadas seguindo padrões SOLID e arquitetura limpa.## DescriçãoA professional, clean-architecture task management system built in Python with modern development practices, following SOLID principles and industry best practices.

## Funcionalidades

- **Gerenciamento completo**: Adicionar, editar, remover e listar tarefasSistema completo para gerenciar tarefas com interface de terminal interativa, persistência de dados JSON e funcionalidades avançadas seguindo padrões SOLID e arquitetura limpa.

- **Sistema de prioridades**: Alta, Média e Baixa com cores diferenciadas  
- **Categorias personalizáveis**: Organize suas tarefas por contexto
- **Datas de vencimento**: Alertas automáticos para tarefas vencidas
- **Status dinâmicos**: Pendente, Em Progresso, Concluída## Funcionalidades## 📋 DescriçãoA professional, clean-architecture task management system built in Python with modern development practices, following SOLID principles and industry best practices.A professional, clean-architecture task management system built in Python with modern development practices.
- **Busca avançada**: Por título, ID, categoria, prioridade e status
- **Filtros e ordenação**: Organize por múltiplos critérios
- **Relatórios**: Análises detalhadas e exportação em TXT/JSON
- **Sistema de backup**: Recuperação automática em caso de problemas- **Gerenciamento completo**: Adicionar, editar, remover e listar tarefas
- **Interface colorida**: Terminal com cores contextuais
- **Validação robusta**: Entrada do usuário validada em tempo real- **Sistema de prioridades**: Alta, Média e Baixa com cores diferenciadas  


## Tecnologias Utilizadas

- **Python 3.8+** com anotações de tipo completas
- **colorama** para cores multiplataforma no terminal
- **setuptools** para empacotamento profissional- **Status dinâmicos**: Pendente, Em Progresso, Concluída
- **JSON** para persistência estruturada de dados
- **datetime** para manipulação de datas
- **pathlib** para manipulação de caminhos
- **enum** para constantes tipadas- **Filtros e ordenação**: Organize por múltiplos critérios## ✨ Funcionalidades Implementadas## 📋 Descrição## 📋 Descrição
- **UUID** para identificadores únicos

## Estrutura do Projeto

- **Sistema de backup**: Recuperação automática em caso de problemas

```

sistema_tarefas_novo/- **Interface colorida**: Terminal com cores contextuais

├── main.py                     # Ponto de entrada principal  

├── setup.py                    # Configuração do pacote- **Validação robusta**: Entrada do usuário validada em tempo real- ✅ **Adicionar/Editar/Remover** tarefas com validação robustaSistema completo de gerenciamento de tarefas desenvolvido em Python com interface terminal interativa, persistência de dados e funcionalidades avançadas seguindo padrões SOLID e arquitetura limpa.Sistema completo de gerenciamento de tarefas desenvolvido em Python com interface terminal interativa, persistência de dados e funcionalidades avançadas seguindo padrões SOLID e arquitetura limpa.

├── README.md                   # Esta documentação

├── .gitignore                  # Arquivos ignorados pelo Git

└── src/                        # Código fonte

    ├── models/                 # Entidades de negócio## Tecnologias- ✅ **Sistema de prioridades** (Alta 🔴, Média 🟡, Baixa 🟢)

    │   ├── task.py            # Classe Task principal

    │   └── enums/             # Enumerações

    │       ├── priority.py    # Prioridades (LOW, MEDIUM, HIGH)

    │       └── status.py      # Status das tarefas- **Python 3.8+** com type hints completos- ✅ **Categorias personalizáveis** e organizadas

    ├── services/              # Lógica de negócio

    │   ├── manager.py         # Gerenciador de tarefas- **colorama** para cores multiplataforma no terminal

    │   └── persistence.py     # Persistência de dados

    ├── presentation/          # Interface do usuário- **setuptools** para empacotamento profissional- ✅ **Datas de vencimento** com alertas automáticos

    │   ├── interface.py       # Interface principal

    │   └── formatters.py      # Formatação de saída- **JSON** para persistência estruturada de dados

    └── exceptions/            # Tratamento de erros

        ├── task_error.py      # Exceção base- **datetime** para manipulação de datas- ✅ **Status dinâmicos** (Pendente ⏳, Em Progresso 🔄, Concluída ✅)## ✨ Funcionalidades Implementadas## ✨ Funcionalidades Implementadas

        └── task_validation_error.py # Erros de validação

```- **pathlib** para manipulação de caminhos



## Arquitetura- **enum** para constantes tipadas- ✅ **Busca avançada** por título, ID, categoria, prioridade e status



O projeto segue os princípios de **Arquitetura Limpa** com separação clara de responsabilidades:- **UUID** para identificadores únicos



### Modelos- ✅ **Filtros e ordenação** por múltiplos critérios- ✅ **Adicionar/Editar/Remover** tarefas com validação robusta- ✅ **Adicionar/Editar/Remover** tarefas com validação

Entidades puras de negócio sem dependências externas. Contém a classe `Task` e enums `Priority` e `Status`.

## Estrutura do Projeto

### Serviços  

Lógica de negócio e orquestração. O `TaskManager` gerencia operações CRUD e o `TaskPersistence` cuida da persistência.- ✅ **Relatórios detalhados** com estatísticas



### Apresentação```

Interface do usuário e formatação. A `UserInterface` gerencia menus e interações, enquanto `TaskFormatter` cuida da apresentação.

sistema_tarefas_novo/- ✅ **Sistema de backup automático** com recuperação- ✅ **Sistema de prioridades** (Alta 🔴, Média 🟡, Baixa 🟢)- ✅ **Sistema de prioridades** (Alta 🔴, Média 🟡, Baixa 🟢)

### Exceções

Tratamento centralizado de erros com exceções customizadas tipadas.├── main.py                     # Entry point principal  



## Como Executar├── setup.py                    # Configuração do pacote- ✅ **Interface colorida e intuitiva** no terminal



### Instalação Simples├── README.md                   # Esta documentação

```bash

# Pré-requisito├── .gitignore                  # Arquivos ignorados pelo Git- ✅ **Persistência em JSON** com tratamento de erros- ✅ **Categorias personalizáveis** e organizadas- ✅ **Categorias personalizáveis** e organizadas

pip install colorama

└── src/                        # Código fonte

# Executar

cd sistema_tarefas_novo    ├── models/                 # Entidades de negócio- ✅ **Exportação** em TXT e JSON

python main.py

```    │   ├── task.py            # Classe Task principal



### Instalação Profissional    │   └── enums/             # Enumerações- ✅ **Validação robusta** de entrada do usuário- ✅ **Datas de vencimento** com alertas automáticos- ✅ **Datas de vencimento** com alertas automáticos

```bash

# Instalar como pacote em modo desenvolvimento    │       ├── priority.py    # Prioridades (LOW, MEDIUM, HIGH)

cd sistema_tarefas_novo

pip install -e .    │       └── status.py      # Status das tarefas- ✅ **Arquitetura modular** com separação de responsabilidades



# Executar via linha de comando    ├── services/              # Lógica de negócio

task-manager

# ou    │   ├── manager.py         # Gerenciador de tarefas- ✅ **Status dinâmicos** (Pendente ⏳, Em Progresso 🔄, Concluída ✅)- ✅ **Status dinâmicos** (Pendente ⏳, Em Progresso 🔄, Concluída ✅)

tm

```    │   └── persistence.py     # Persistência de dados



## Como Usar    ├── presentation/          # Interface do usuário## 🛠️ Tecnologias Utilizadas



### Menu Principal    │   ├── interface.py       # Interface principal

1. **Adicionar Nova Tarefa** - Cria tarefa com validação completa

2. **Listar Todas as Tarefas** - Visualiza em tabela formatada    │   └── formatters.py      # Formatação de saída- ✅ **Busca avançada** por título, ID, categoria, prioridade e status- ✅ **Busca avançada** por título, ID, categoria, prioridade e status

3. **Buscar Tarefas** - Busca por diferentes critérios

4. **Filtrar e Ordenar** - Organiza tarefas por critérios    └── exceptions/            # Tratamento de erros

5. **Editar Tarefa** - Modifica propriedades das tarefas

6. **Remover Tarefa** - Remove com confirmação de segurança        ├── task_error.py      # Exceção base- **Python 3.8+** com type hints completos

7. **Relatórios e Estatísticas** - Análises e exportação

8. **Configurações** - Backup, restore, informações        └── task_validation_error.py # Erros de validação

9. **Sair** - Finaliza com confirmação

```- **colorama** - Cores multiplataforma no terminal- ✅ **Filtros e ordenação** por múltiplos critérios- ✅ **Filtros e ordenação** por múltiplos critérios

### Recursos Avançados

- **Interface colorida** com contexto (verde=sucesso, vermelho=erro)

- **Validação inteligente** em tempo real

- **Salvamento automático** após cada operação## Arquitetura- **setuptools** - Empacotamento e distribuição profissional

- **Backup automático** dos últimos 5 estados

- **Busca flexível** por múltiplos critérios

- **Exportação** em diferentes formatos

O projeto segue os princípios de **Clean Architecture** com separação clara de responsabilidades:- **JSON** - Persistência de dados estruturada- ✅ **Relatórios detalhados** com estatísticas- ✅ **Relatórios detalhados** com estatísticas

## Desenvolvimento



### Configuração para Desenvolvedores

```bash### Models- **datetime** - Manipulação de datas e timestamps

# 1. Clone o projeto

git clone <repositorio>Entidades puras de negócio sem dependências externas. Contém a classe `Task` e enums `Priority` e `Status`.

cd sistema_tarefas_novo

- **pathlib** - Manipulação moderna de caminhos- ✅ **Sistema de backup automático** com recuperação- ✅ **Sistema de backup automático** com recuperação

# 2. Instale em modo desenvolvimento

pip install -e .### Services  



# 3. ExecuteLógica de negócio e orquestração. O `TaskManager` gerencia operações CRUD e o `TaskPersistence` cuida da persistência.- **enum** - Enumerações tipadas para constantes

python main.py

```



### Arquivos Principais### Presentation- **UUID** - Identificadores únicos thread-safe- ✅ **Interface colorida e intuitiva** no terminal- ✅ **Interface colorida e intuitiva** no terminal



1. **`src/models/task.py`** - Entidade central do sistemaInterface do usuário e formatação. A `UserInterface` gerencia menus e interações, enquanto `TaskFormatter` cuida da apresentação.

2. **`src/services/manager.py`** - Lógica de negócio principal

3. **`src/presentation/interface.py`** - Interface do usuário

4. **`src/services/persistence.py`** - Gerenciamento de dados

5. **`main.py`** - Ponto de entrada da aplicação### Exceptions



### Padrões ImplementadosTratamento centralizado de erros com exceções customizadas tipadas.## 🏗️ Arquitetura do Projeto- ✅ **Persistência em JSON** com tratamento de erros- ✅ **Persistência em JSON** com tratamento de erros

- **Padrão Repository** para acesso a dados

- **Camada de Serviço** para lógica de negócio

- **Padrão Strategy** para formatação

- **Padrão Command** no sistema de menus## Como Executar



## Conceitos Técnicos



### Programação Orientada a Objetos### Instalação Simples### 📁 Estrutura de Diretórios (src/ layout)- ✅ **Exportação** em TXT e JSON- ✅ **Exportação** em TXT e JSON

- Classes com encapsulamento adequado

- Herança através de exceções customizadas```bash

- Composição na arquitetura de serviços

- Métodos especiais Python# Pré-requisito



### Estruturas de Dadospip install colorama

- Compreensões de lista para filtros

- Compreensões de dicionário para transformações```- ✅ **Validação robusta** de entrada do usuário- ✅ **Validação robusta** de entrada do usuário

- Enums para constantes tipadas

- Anotações de tipo para documentação# Executar



### Tratamento de Arquivoscd sistema_tarefas_novosistema_tarefas_novo/

- Gerenciadores de contexto com `with`

- Serialização JSON customizadapython main.py

- Tratamento específico de exceções

- Sistema automático de backup```├── main.py                     # 🎯 Entry point principal  - ✅ **Arquitetura modular** com separação de responsabilidades



## Solução de Problemas



### Problemas Comuns### Instalação Profissional├── setup.py                    # ⚙️ Configuração do pacote



**Erro de Importação**```bash

```

ModuleNotFoundError: No module named '...'# Instalar como pacote em modo desenvolvimento├── README.md                   # 📖 Documentação completa## 🛠️ Tecnologias Utilizadas

```

**Solução**: Execute `pip install -e .` no diretório do projetocd sistema_tarefas_novo



**Arquivo JSON Corrompido**pip install -e .├── .gitignore                  # 🚫 Arquivos ignorados pelo Git

```

JSONDecodeError: Expecting property name

```

**Solução**: O sistema usa backup automático para recuperar dados# Executar via linha de comando└── src/                        # 📂 CÓDIGO FONTE## 🛠️ Tecnologias Utilizadas- **Python 3.12+**



**Terminal sem Cores**task-manager

```

Códigos ANSI visíveis no terminal# ou    ├── models/                 # 🏛️ Entidades de Domínio

```

**Solução**: Instale colorama com `pip install colorama`tm



## Estatísticas```    │   ├── task.py            # Entidade Task principal- **Python 3.8+** com type hints completos- **colorama** - Cores no terminal



- **1200+ linhas** de código Python limpo

- **4 camadas** arquiteturais

- **20+ funcionalidades** implementadas## Como Usar    │   └── enums/             # Enumerações tipadas

- **100% anotações de tipo** para melhor IDE

- **Zero docstrings** - código autodocumentado

- **3 níveis** de tratamento de erros

- **Estrutura src/** profissional### Menu Principal    │       ├── priority.py    # Priority (LOW, MEDIUM, HIGH)- **colorama** - Cores multiplataforma no terminal- **json** - Persistência de dados



## Extensões Futuras1. **Adicionar Nova Tarefa** - Cria tarefa com validação completa



### Fáceis2. **Listar Todas as Tarefas** - Visualiza em tabela formatada    │       └── status.py      # Status (PENDING, IN_PROGRESS, COMPLETED)

- Novos campos para tarefas (etiquetas, responsável)

- Níveis adicionais de prioridade3. **Buscar Tarefas** - Busca por diferentes critérios

- Categorias personalizadas

- Novos formatos de exportação4. **Filtrar e Ordenar** - Organiza tarefas por critérios    ├── services/              # 🔧 Lógica de Negócio- **setuptools** - Empacotamento e distribuição profissional- **datetime** - Manipulação de datas



### Médias5. **Editar Tarefa** - Modifica propriedades das tarefas

- Persistência em banco de dados

- Dependências entre tarefas6. **Remover Tarefa** - Remove com confirmação de segurança    │   ├── manager.py         # TaskManager - operações CRUD

- Tarefas recorrentes

- Modelos de tarefas7. **Relatórios e Estatísticas** - Análises e exportação



### Avançadas8. **Configurações** - Backup, restore, informações    │   └── persistence.py     # TaskPersistence - camada de dados- **JSON** - Persistência de dados estruturada- **pathlib** - Manipulação de caminhos

- API REST com FastAPI

- Interface web9. **Sair** - Finaliza com confirmação

- Suporte multi-usuário

- Sincronização em nuvem    ├── presentation/          # 🎨 Interface do Usuário



## Convenções de Código### Recursos Avançados



- **Classes**: PascalCase (`TaskManager`)- **Interface colorida** com contexto (verde=sucesso, vermelho=erro)    │   ├── interface.py       # UserInterface - sistema de menus- **datetime** - Manipulação de datas e timestamps- **enum** - Enumerações tipadas

- **Métodos**: snake_case (`add_task()`)

- **Constantes**: MAIÚSCULAS (`Priority.HIGH`)- **Validação inteligente** em tempo real

- **Arquivos**: snake_case (`task_error.py`)

- **Anotações de tipo**: Obrigatório em métodos públicos- **Salvamento automático** após cada operação    │   └── formatters.py      # TaskFormatter - formatação de saída

- **Sem docstrings**: Código autodocumentado

- **Backup automático** dos últimos 5 estados

## Desenvolvedor

- **Busca flexível** por múltiplos critérios    └── exceptions/            # ⚠️ Tratamento de Erros- **pathlib** - Manipulação moderna de caminhos

**Pedro** - Sistema desenvolvido seguindo as melhores práticas da indústria de software.

- **Exportação** em diferentes formatos

## Histórico de Versões

        ├── task_error.py      # TaskError - exceção base

**v1.0.0** (11/10/2025)

- Arquitetura limpa implementada## Desenvolvimento

- Estrutura src/ profissional  

- Interface em português, código em inglês        └── task_validation_error.py # TaskValidationError - validação- **enum** - Enumerações tipadas para constantes## 📁 Estrutura do Projeto

- Sistema de empacotamento com setuptools

- Documentação completa consolidada### Setup para Desenvolvedores



---```bash```



Sistema completo e pronto para produção!# 1. Clone o projeto

git clone <repositorio>- **UUID** - Identificadores únicos thread-safe```

cd sistema_tarefas_novo

### 🔄 Padrões Arquiteturais

# 2. Instale em modo desenvolvimento

pip install -e .sistema_tarefas_novo/



# 3. Execute#### 🏛️ Clean Architecture

python main.py

```- **Models**: Entidades puras de negócio sem dependências externas## 🏗️ Arquitetura do Projeto├── main.py              # 🚀 Programa principal (EXECUTE ESTE)



### Arquivos Principais- **Services**: Lógica de negócio e orquestração de operações



1. **`src/models/task.py`** - Entidade central do sistema- **Presentation**: Interface do usuário e formatação de dados├── tarefa.py            # 📋 Classe Tarefa com Enums

2. **`src/services/manager.py`** - Lógica de negócio principal

3. **`src/presentation/interface.py`** - Interface do usuário- **Exceptions**: Tratamento centralizado e tipado de erros

4. **`src/services/persistence.py`** - Gerenciamento de dados

5. **`main.py`** - Ponto de entrada da aplicação### 📁 Estrutura de Diretórios (src/ layout)├── gerenciador.py       # 🗂️ Lógica de gerenciamento



### Padrões Implementados#### 🔄 Repository Pattern

- **Repository Pattern** para acesso a dados

- **Service Layer** para lógica de negócio```python```├── persistencia.py      # 💾 Sistema de arquivos e backup

- **Strategy Pattern** para formatação

- **Command Pattern** no sistema de menus# TaskPersistence atua como repositório



## Conceitos Técnicosclass TaskPersistence:sistema_tarefas_novo/├── interface.py         # 🎨 Interface do usuário



### Programação Orientada a Objetos    def save_tasks(tasks) -> bool     # CREATE/UPDATE

- Classes com encapsulamento adequado

- Herança através de exceções customizadas    def load_tasks() -> List[Task]    # READ├── main.py                     # 🎯 Entry point principal  ├── tarefas.json         # 📄 Dados das tarefas (criado automaticamente)

- Composição na arquitetura de serviços

- Métodos especiais Python    def create_backup() -> None       # BACKUP



### Estruturas de Dados```├── setup.py                    # ⚙️ Configuração do pacote├── backups/             # 📁 Pasta de backups automáticos

- List comprehensions para filtros

- Dictionary comprehensions para transformações

- Enums para constantes tipadas

- Type hints para documentação#### 🎯 Service Layer Pattern├── README.md                   # 📖 Documentação completa├── README.md            # 📖 Este arquivo



### Tratamento de Arquivos```python

- Context managers com `with`

- JSON serialization customizada# TaskManager orquestra operações de negócio├── .gitignore                  # 🚫 Arquivos ignorados pelo Git└── relatorio_*.txt      # 📊 Relatórios exportados

- Tratamento específico de exceções

- Sistema automático de backupclass TaskManager:



## Troubleshooting    def add_task() -> Task           # Regras + Persistência└── src/                        # 📂 CÓDIGO FONTE```



### Problemas Comuns    def find_by_title() -> List      # Busca com lógica



**Erro de Import**    def get_overdue_tasks() -> List  # Filtros inteligentes    ├── models/                 # 🏛️ Entidades de Domínio

```

ModuleNotFoundError: No module named '...'```

```

**Solução**: Execute `pip install -e .` no diretório do projeto    │   ├── task.py            # Entidade Task principal## 🚀 Como Executar



**Arquivo JSON Corrompido**## 🚀 Como Executar

```

JSONDecodeError: Expecting property name    │   └── enums/             # Enumerações tipadas

```

**Solução**: O sistema usa backup automático para recuperar dados### Pré-requisitos



**Terminal sem Cores**```bash    │       ├── priority.py    # Priority (LOW, MEDIUM, HIGH)### Pré-requisitos

```

Códigos ANSI visíveis no terminalpip install colorama

```

**Solução**: Instale colorama com `pip install colorama````    │       └── status.py      # Status (PENDING, IN_PROGRESS, COMPLETED)```bash



## Estatísticas



- **1200+ linhas** de código Python limpo### Instalação Profissional (Recomendado)    ├── services/              # 🔧 Lógica de Negóciopip install colorama

- **4 camadas** arquiteturais

- **20+ funcionalidades** implementadas```bash

- **100% type hints** para melhor IDE

- **Zero docstrings** - código autodocumentado# Clone ou baixe o projeto    │   ├── manager.py         # TaskManager - operações CRUD```

- **3 níveis** de tratamento de erros

- **Estrutura src/** profissionalcd sistema_tarefas_novo



## Extensões Futuras    │   └── persistence.py     # TaskPersistence - camada de dados



### Fáceis# Instalar em modo desenvolvimento

- Novos campos para tarefas (tags, responsável)

- Níveis adicionais de prioridadepip install -e .    ├── presentation/          # 🎨 Interface do Usuário### Execução

- Categorias personalizadas

- Novos formatos de exportação



### Médias# Executar via command line    │   ├── interface.py       # UserInterface - sistema de menus```bash

- Persistência em banco de dados

- Dependências entre tarefastask-manager

- Tarefas recorrentes

- Templates de tarefas# ou    │   └── formatters.py      # TaskFormatter - formatação de saída# Navegue até a pasta do projeto



### Avançadastm

- API REST com FastAPI

- Interface web```    └── exceptions/            # ⚠️ Tratamento de Erroscd sistema_tarefas_novo

- Suporte multi-usuário

- Sincronização em nuvem



## Convenções de Código### Execução Direta        ├── task_error.py      # TaskError - exceção base



- **Classes**: PascalCase (`TaskManager`)```bash

- **Métodos**: snake_case (`add_task()`)

- **Constantes**: UPPER_CASE (`Priority.HIGH`)# Navegue até a pasta do projeto        └── task_validation_error.py # TaskValidationError - validação# Execute o programa principal

- **Arquivos**: snake_case (`task_error.py`)

- **Type hints**: Obrigatório em métodos públicoscd sistema_tarefas_novo

- **Sem docstrings**: Código autodocumentado

```python main.py

## Desenvolvedor

# Execute o programa principal

**Pedro** - Sistema desenvolvido seguindo as melhores práticas da indústria de software.

python main.py```

## Histórico

```

**v1.0.0** (11/10/2025)

- Arquitetura limpa implementada### 🔄 Padrões Arquiteturais

- Estrutura src/ profissional  

- Interface em português, código em inglês## 🎮 Como Usar

- Sistema de empacotamento com setuptools

- Documentação completa consolidada## 🎮 Como Usar



---### Menu Principal



Sistema completo e pronto para produção!1. **➕ Adicionar Nova Tarefa** - Cria tarefa com validação completa#### 🏛️ **Clean Architecture**

2. **📋 Listar Todas as Tarefas** - Visualiza em tabela formatada

3. **🔍 Buscar Tarefas** - 5 tipos de busca diferentes- **Models**: Entidades puras de negócio sem dependências externas### Menu Principal

4. **📊 Filtrar e Ordenar** - Organiza por diversos critérios

5. **✏️ Editar Tarefa** - Modifica status, prioridade, categoria, etc.- **Services**: Lógica de negócio e orquestração de operações1. **➕ Adicionar Nova Tarefa** - Cria tarefa com todos os dados

6. **🗑️ Remover Tarefa** - Remove com confirmação de segurança

7. **📈 Relatórios e Estatísticas** - Análises detalhadas e exportação- **Presentation**: Interface do usuário e formatação de dados2. **📋 Listar Todas as Tarefas** - Visualiza tarefas em tabela formatada

8. **⚙️ Configurações** - Backup, restore, informações do sistema

9. **🚪 Sair** - Finaliza com confirmação- **Exceptions**: Tratamento centralizado e tipado de erros3. **🔍 Buscar Tarefas** - 5 tipos de busca diferentes



### Funcionalidades Avançadas4. **📊 Filtrar e Ordenar** - Organiza por diversos critérios

- **🎨 Interface colorida** contextual (verde=sucesso, vermelho=erro)

- **🛡️ Validação inteligente** com type hints e exceções customizadas#### 🔄 **Repository Pattern**5. **✏️ Editar Tarefa** - Modifica status, prioridade, categoria, etc.

- **💾 Salvamento automático** a cada operação

- **🔄 Sistema de backup** com rotação automática dos 5 mais recentes```python6. **🗑️ Remover Tarefa** - Remove com confirmação de segurança

- **📊 Tabelas formatadas** com alinhamento profissional

- **🚨 Alertas de vencimento** baseados na data atual# TaskPersistence atua como repositório7. **📈 Relatórios e Estatísticas** - Análises e exportação

- **🔍 Busca flexível** por múltiplos critérios simultaneamente

class TaskPersistence:8. **⚙️ Configurações** - Backup, restore, informações do sistema

## 🔧 Desenvolvimento

    def save_tasks(tasks) -> bool     # CREATE/UPDATE9. **🚪 Sair** - Finaliza com confirmação

### 🛠️ Setup para Novos Desenvolvedores

1. **Clone** o repositório    def load_tasks() -> List[Task]    # READ

2. **Instale** dependências: `pip install -e .`

3. **Execute** testes: `python main.py`    def create_backup() -> None       # BACKUP### Funcionalidades Avançadas

4. **IDE**: VS Code com settings pré-configurados

```- **🎨 Interface colorida** por contexto (verde=sucesso, vermelho=erro)

### 🏗️ Ciclo de Vida da Aplicação

- **🛡️ Validação inteligente** de todas as entradas

#### 1. Inicialização

```python#### 🎯 **Service Layer Pattern**- **💾 Salvamento automático** a cada alteração

main.py → verificação de dependências → UserInterface()

``````python- **🔄 Sistema de backup** com os 5 mais recentes



#### 2. Carregamento de Dados# TaskManager orquestra operações de negócio- **📊 Tabelas formatadas** com alinhamento profissional

```python

TaskManager() → TaskPersistence() → load_tasks() → JSON parsingclass TaskManager:- **🚨 Alertas de vencimento** automáticos

```

    def add_task() -> Task           # Regras + Persistência

#### 3. Loop Principal

```python    def find_by_title() -> List      # Busca com lógica## 🧠 Conceitos de Programação Implementados

while True:

    show_menu() → get_input() → process_action() → save_data()    def get_overdue_tasks() -> List  # Filtros inteligentes

```

```### Programação Orientada a Objetos

#### 4. Persistência

```python- **Classes e Objetos** (Tarefa, GerenciadorTarefas, etc.)

Qualquer alteração → auto_save() → backup_creation() → JSON write

```## 🚀 Como Executar- **Encapsulamento** de dados e métodos



### 🎯 Pontos de Extensão- **Métodos especiais** (`__init__`, `__str__`, `__len__`)



#### 📈 Fáceis### Pré-requisitos- **Enums** para valores constantes

- Novos campos de tarefa (tags, responsável, etc.)

- Níveis adicionais de prioridade```bash

- Categorias personalizadas

- Novos formatos de exportaçãopip install colorama### Estruturas de Dados Avançadas



#### 🔧 Médios```- **List comprehensions** para filtros elegantes

- Persistência em banco de dados

- Dependências entre tarefas- **Dictionary comprehensions** para mapeamentos

- Tarefas recorrentes

- Templates de tarefas### Instalação Profissional (Recomendado)- **Sets** para remover duplicatas



#### 🚀 Avançados```bash- **Collections.Counter** para contagens

- API REST com FastAPI

- Suporte multi-usuário# Clone ou baixe o projeto

- Interface web

- Sincronização em nuvemcd sistema_tarefas_novo### Manipulação de Arquivos



## 🧠 Conceitos de Programação Implementados- **Context managers** (`with open`)



### Programação Orientada a Objetos Avançada# Instalar em modo desenvolvimento- **JSON serialization/deserialization**

- **Classes e objetos** com encapsulamento adequado

- **Herança** através de exceções customizadaspip install -e .- **Tratamento de exceções** específicas

- **Polimorfismo** em formatação e validação

- **Composição** na arquitetura de serviços- **Backup e recuperação** automática

- **Métodos especiais** (`__init__`, `__str__`, `__len__`)

# Executar via command line

### Estruturas de Dados Modernas

- **List comprehensions** para filtros elegantestask-manager### Interface e UX

- **Dictionary comprehensions** para transformações

- **Generator expressions** para eficiência de memória# ou- **Loops de menu** profissionais

- **Enums** para constantes tipadas

- **Type hints** para documentação vivatm- **Validação de entrada** robusta



### Tratamento de Arquivos Profissional```- **Formatação visual** com cores

- **Context managers** (`with` statements)

- **JSON serialization/deserialization** customizada- **Tratamento de interrupções** (Ctrl+C)

- **Tratamento de exceções** específico por tipo

- **Sistema de backup** automático e recuperação### Execução Direta



### Padrões de Design Implementados```bash### Funcionalidades Avançadas

- **Repository Pattern** na camada de dados

- **Service Layer** para lógica de negócio# Navegue até a pasta do projeto- **Lambda functions** para ordenação

- **Factory Method** na criação de objetos

- **Strategy Pattern** em formataçãocd sistema_tarefas_novo- **Função next()** com geradores

- **Command Pattern** no sistema de menus

- **Date/time manipulation**

## 📊 Estatísticas do Projeto

# Execute o programa principal- **Error handling** em múltiplas camadas

- **~1200 linhas** de código Python limpo

- **4 camadas** arquiteturais bem definidaspython main.py

- **20+ funcionalidades** implementadas

- **100% type hints** para suporte de IDE```## 📊 Estatísticas do Projeto

- **Zero docstrings** - código autodocumentado

- **Tratamento de erros** em 3 níveis- **~800 linhas** de código Python

- **Backup automático** com rotação

- **Estrutura src/** seguindo boas práticas## 🎮 Como Usar- **4 módulos** especializados



## 🐛 Troubleshooting Comum- **15+ funcionalidades** implementadas



### Problemas de Import### Menu Principal- **3 níveis** de tratamento de erro

- **Sintoma**: `ModuleNotFoundError`

- **Solução**: Verificar se `pip install -e .` foi executado1. **➕ Adicionar Nova Tarefa** - Cria tarefa com validação completa- **Backup automático** integrado



### Arquivos JSON Corrompidos2. **📋 Listar Todas as Tarefas** - Visualiza em tabela formatada

- **Sintoma**: Erro ao carregar dados

- **Solução**: Sistema automático de backup recovery3. **🔍 Buscar Tarefas** - 5 tipos de busca diferentes## 🎯 Possíveis Extensões Futuras



### Problemas de Encoding4. **📊 Filtrar e Ordenar** - Organiza por diversos critérios- 🌐 Interface web com Flask

- **Sintoma**: Caracteres especiais quebrados

- **Solução**: Todos os arquivos usam UTF-8 por padrão5. **✏️ Editar Tarefa** - Modifica status, prioridade, categoria, etc.- 📱 API REST para integração



### Terminal sem Cores6. **🗑️ Remover Tarefa** - Remove com confirmação de segurança- 🔔 Sistema de notificações

- **Sintoma**: Códigos ANSI visíveis

- **Solução**: Colorama detecta automaticamente o terminal7. **📈 Relatórios e Estatísticas** - Análises detalhadas e exportação- 📊 Gráficos visuais com matplotlib



## 📚 Arquivos-Chave para Entender8. **⚙️ Configurações** - Backup, restore, informações do sistema- 🔐 Sistema de usuários



1. **`src/models/task.py`** - Entidade central, comece por aqui!9. **🚪 Sair** - Finaliza com confirmação- ☁️ Sincronização na nuvem

2. **`src/services/manager.py`** - Hub da lógica de negócio

3. **`src/presentation/interface.py`** - Fluxo de interação do usuário

4. **`src/services/persistence.py`** - Gerenciamento de dados

5. **`main.py`** - Bootstrap da aplicação### Funcionalidades Avançadas## 👨‍💻 Desenvolvedor



## 📖 Convenções de Código- **🎨 Interface colorida** contextual (verde=sucesso, vermelho=erro)**Pedro** - Projeto Python completo!



- **Classes**: PascalCase (`TaskManager`, `UserInterface`)- **🛡️ Validação inteligente** com type hints e exceções customizadas

- **Métodos/funções**: snake_case (`add_task()`, `get_valid_input()`)

- **Constantes**: UPPER_CASE (`Priority.HIGH`, `Status.COMPLETED`)- **💾 Salvamento automático** a cada operação## 📅 Histórico

- **Arquivos**: snake_case (`task_error.py`, `user_interface.py`)

- **Variáveis**: snake_case (`task_list`, `user_input`)- **🔄 Sistema de backup** com rotação automática dos 5 mais recentes- **11/10/2025** - ✅ Projeto duplicado com sucesso!

- **Type hints**: Obrigatório em todos os métodos públicos

- **Sem docstrings**: Código autodocumentado e limpo- **📊 Tabelas formatadas** com alinhamento profissional  - Nova versão independente criada



## 🎯 Roadmap Futuro- **🚨 Alertas de vencimento** baseados na data atual  - Todos os módulos copiados e funcionais



- 🌐 Interface web com Flask/FastAPI- **🔍 Busca flexível** por múltiplos critérios simultaneamente  - Pronto para experimentações futuras

- 📱 API REST para integração móvel  

- 🔔 Sistema de notificações

- 📊 Dashboard com gráficos (matplotlib/plotly)

- 🔐 Autenticação e autorização## 🔧 Desenvolvimento---

- ☁️ Sincronização na nuvem (AWS/Azure)

- 🤖 Integração com IA para sugestões

- 📲 App móvel nativo

### 🛠️ Setup para Novos Desenvolvedores🎉 **Projeto duplicado e pronto para uso!** Um sistema completo e profissional desenvolvido em Python!

## 👨‍💻 Desenvolvedor1. **Clone** o repositório

2. **Instale** dependências: `pip install -e .`

**Pedro** - Sistema profissional desenvolvido seguindo as melhores práticas da indústria3. **Execute** testes: `python main.py`

4. **IDE**: VS Code com settings pré-configurados

## 📅 Histórico de Versões

### 🏗️ Ciclo de Vida da Aplicação

- **v1.0.0** (11/10/2025) - ✅ Versão inicial completa

  - Arquitetura limpa implementada#### 1. **Inicialização**

  - Estrutura src/ profissional```python

  - Interface em português, código em inglêsmain.py → verificação de dependências → UserInterface()

  - Sistema de empacotamento com setuptools```

  - Documentação consolidada

#### 2. **Carregamento de Dados**

---```python

TaskManager() → TaskPersistence() → load_tasks() → JSON parsing

🎉 **Sistema completo e pronto para produção!** Desenvolvido com paixão e seguindo padrões de classe mundial! 🚀```

#### 3. **Loop Principal**
```python
while True:
    show_menu() → get_input() → process_action() → save_data()
```

#### 4. **Persistência**
```python
Qualquer alteração → auto_save() → backup_creation() → JSON write
```

### 🎯 Pontos de Extensão

#### 📈 **Fáceis**
- Novos campos de tarefa (tags, responsável, etc.)
- Níveis adicionais de prioridade
- Categorias personalizadas
- Novos formatos de exportação

#### 🔧 **Médios**
- Persistência em banco de dados
- Dependências entre tarefas
- Tarefas recorrentes
- Templates de tarefas

#### 🚀 **Avançados**
- API REST com FastAPI
- Suporte multi-usuário
- Interface web
- Sincronização em nuvem

## 🧠 Conceitos de Programação Implementados

### Programação Orientada a Objetos Avançada
- **Classes e objetos** com encapsulamento adequado
- **Herança** através de exceções customizadas
- **Polimorfismo** em formatação e validação
- **Composição** na arquitetura de serviços
- **Métodos especiais** (`__init__`, `__str__`, `__len__`)

### Estruturas de Dados Modernas
- **List comprehensions** para filtros elegantes
- **Dictionary comprehensions** para transformações
- **Generator expressions** para eficiência de memória
- **Enums** para constantes tipadas
- **Type hints** para documentação viva

### Tratamento de Arquivos Profissional
- **Context managers** (`with` statements)
- **JSON serialization/deserialization** customizada
- **Tratamento de exceções** específico por tipo
- **Sistema de backup** automático e recuperação

### Padrões de Design Implementados
- **Repository Pattern** na camada de dados
- **Service Layer** para lógica de negócio
- **Factory Method** na criação de objetos
- **Strategy Pattern** em formatação
- **Command Pattern** no sistema de menus

## 📊 Estatísticas do Projeto
- **~1200 linhas** de código Python limpo
- **4 camadas** arquiteturais bem definidas
- **20+ funcionalidades** implementadas
- **100% type hints** para suporte de IDE
- **Zero docstrings** - código autodocumentado
- **Tratamento de erros** em 3 níveis
- **Backup automático** com rotação
- **Estrutura src/** seguindo boas práticas

## 🐛 Troubleshooting Comum

### Problemas de Import
- **Sintoma**: `ModuleNotFoundError`
- **Solução**: Verificar se `pip install -e .` foi executado

### Arquivos JSON Corrompidos
- **Sintoma**: Erro ao carregar dados
- **Solução**: Sistema automático de backup recovery

### Problemas de Encoding
- **Sintoma**: Caracteres especiais quebrados
- **Solução**: Todos os arquivos usam UTF-8 por padrão

### Terminal sem Cores
- **Sintoma**: Códigos ANSI visíveis
- **Solução**: Colorama detecta automaticamente o terminal

## 📚 Arquivos-Chave para Entender

1. **`src/models/task.py`** - Entidade central, comece por aqui!
2. **`src/services/manager.py`** - Hub da lógica de negócio
3. **`src/presentation/interface.py`** - Fluxo de interação do usuário
4. **`src/services/persistence.py`** - Gerenciamento de dados
5. **`main.py`** - Bootstrap da aplicação

## 📖 Convenções de Código

- **Classes**: PascalCase (`TaskManager`, `UserInterface`)
- **Métodos/funções**: snake_case (`add_task()`, `get_valid_input()`)
- **Constantes**: UPPER_CASE (`Priority.HIGH`, `Status.COMPLETED`)
- **Arquivos**: snake_case (`task_error.py`, `user_interface.py`)
- **Variáveis**: snake_case (`task_list`, `user_input`)
- **Type hints**: Obrigatório em todos os métodos públicos
- **Sem docstrings**: Código autodocumentado e limpo

## 🎯 Roadmap Futuro
- 🌐 Interface web com Flask/FastAPI
- 📱 API REST para integração móvel  
- 🔔 Sistema de notificações
- 📊 Dashboard com gráficos (matplotlib/plotly)
- 🔐 Autenticação e autorização
- ☁️ Sincronização na nuvem (AWS/Azure)
- 🤖 Integração com IA para sugestões
- 📲 App móvel nativo

## 👨‍💻 Desenvolvedor
**Pedro** - Sistema profissional desenvolvido seguindo as melhores práticas da indústria

## 📅 Histórico de Versões
- **v1.0.0** (11/10/2025) - ✅ Versão inicial completa
  - Arquitetura limpa implementada
  - Estrutura src/ profissional
  - Interface em português, código em inglês
  - Sistema de empacotamento com setuptools
  - Documentação consolidada

---

🎉 **Sistema completo e pronto para produção!** Desenvolvido com paixão e seguindo padrões de classe mundial! 🚀