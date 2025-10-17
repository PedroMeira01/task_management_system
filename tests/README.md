# 🧪 Testes do Sistema de Tarefas

Este diretório contém todos os testes automatizados do sistema de gerenciamento de tarefas.

## 📁 Estrutura dos Testes

```
tests/
├── __init__.py                     # Pacote principal de testes
├── conftest.py                     # Configurações e fixtures compartilhadas
├── fixtures/                       # Dados de teste reutilizáveis
├── unit/                          # Testes unitários
│   ├── models/                    # Testes dos modelos
│   │   └── test_task.py          # Testes da classe Task
│   ├── services/                  # Testes dos serviços
│   │   └── test_task_service.py  # Testes do TaskService
│   ├── repositories/              # Testes dos repositórios
│   ├── validators/                # Testes dos validadores
│   │   └── test_task_validator.py # Testes do TaskValidator
│   └── presentation/              # Testes da camada de apresentação
└── integration/                   # Testes de integração
    └── test_task_flow.py         # Testes do fluxo completo
```

## 🚀 Como Executar os Testes

### 1. Instalar Dependências
```bash
python run_tests.py install
```

### 2. Executar Todos os Testes
```bash
python run_tests.py all
```

### 3. Executar Apenas Testes Unitários
```bash
python run_tests.py unit
```

### 4. Executar Apenas Testes de Integração
```bash
python run_tests.py integration
```

### 5. Executar com Cobertura
```bash
python run_tests.py all --coverage
```

### 6. Executar com Verbosidade
```bash
python run_tests.py all --verbose
```

## 📊 Tipos de Teste

### 🔬 **Testes Unitários** (`tests/unit/`)
- Testam componentes isoladamente
- Usam mocks para dependências externas
- Rápidos e focados
- Cobertura de:
  - Modelos (Task, enums)
  - Serviços (TaskService, SearchService)
  - Validadores (TaskValidator)
  - Repositórios (isoladamente)

### 🔗 **Testes de Integração** (`tests/integration/`)
- Testam interação entre componentes
- Usam banco de dados real (em memória)
- Testam fluxos completos
- Cobertura de:
  - Criação → Busca → Atualização → Exclusão
  - Integração Service ↔ Repository
  - Funcionalidades de busca e filtros

## 🛠️ Ferramentas e Frameworks

- **pytest**: Framework principal de testes
- **pytest-cov**: Relatórios de cobertura
- **pytest-mock**: Mocking avançado
- **SQLite in-memory**: Banco de dados para testes

## 📋 Fixtures Disponíveis

### Banco de Dados
- `clean_database`: Banco limpo para cada teste
- `service_container`: Container configurado

### Dados de Teste
- `sample_task`: Tarefa de exemplo
- `multiple_tasks`: Lista de tarefas variadas
- `task_repository`: Repository configurado
- `task_service`: TaskService configurado
- `search_service`: SearchService configurado

## 🎯 Boas Práticas

### ✅ **Nomenclatura**
- Classes: `TestNomeClasse`
- Métodos: `test_acao_cenario_resultado`
- Exemplo: `test_create_task_valid_data_success`

### ✅ **Estrutura AAA**
```python
def test_example(self):
    # Arrange (Preparar)
    task = Task("Teste")
    
    # Act (Executar)
    result = task.mark_as_completed()
    
    # Assert (Verificar)
    assert task.status == Status.COMPLETED
```

### ✅ **Isolamento**
- Cada teste é independente
- Use fixtures para setup/teardown
- Mocke dependências externas

### ✅ **Cobertura**
- Tente atingir >90% de cobertura
- Teste casos de sucesso E falha
- Teste validações e edge cases

## 📈 Relatórios

Após executar com `--coverage`, você encontrará:
- **Terminal**: Resumo da cobertura
- **htmlcov/index.html**: Relatório detalhado HTML

## 🚨 Troubleshooting

### Problema: Import errors
**Solução**: Verifique se o `conftest.py` está adicionando `src/` ao PYTHONPATH

### Problema: Testes lentos
**Solução**: Use mais mocks nos testes unitários, reserve I/O para integração

### Problema: Falhas intermitentes
**Solução**: Verifique isolamento entre testes, use `clean_database` fixture

## 🔄 CI/CD Integration

Para integrar com CI/CD, use:
```bash
# Instalar dependências
pip install -r requirements-test.txt

# Executar testes com cobertura
pytest tests/ --cov=src --cov-report=xml

# Verificar cobertura mínima
pytest tests/ --cov=src --cov-fail-under=90
```