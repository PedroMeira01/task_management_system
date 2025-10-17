# Task Management API

Uma API REST completa para gerenciamento de tarefas construída com FastAPI e Clean Architecture.

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.12+
- pip

### Instalação

1. **Clone e navegue para o projeto:**
```bash
cd sistema_tarefas_novo
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Configure o ambiente (opcional):**
```bash
cp .env.example .env
# Edite o arquivo .env conforme necessário
```

4. **Inicie o servidor:**
```bash
python api_server.py
```

Ou usando uvicorn diretamente:
```bash
uvicorn src.presentation.api.app:create_app --factory --reload
```

5. **Acesse a documentação:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📋 Endpoints Disponíveis

### 🏠 Raiz
- `GET /` - Informações da API

### 🏥 Sistema
- `GET /api/v1/system/health` - Health check
- `GET /api/v1/system/statistics` - Estatísticas do sistema
- `GET /api/v1/system/categories` - Listar categorias
- `POST /api/v1/system/backup` - Criar backup
- `DELETE /api/v1/system/tasks/completed` - Limpar tarefas concluídas

### ✅ Tarefas
- `GET /api/v1/tasks` - Listar tarefas (com filtros e paginação)
- `POST /api/v1/tasks` - Criar nova tarefa
- `GET /api/v1/tasks/{id}` - Obter tarefa por ID
- `PUT /api/v1/tasks/{id}` - Atualizar tarefa
- `DELETE /api/v1/tasks/{id}` - Deletar tarefa

## 📝 Exemplos de Uso

### Criar uma Tarefa

```bash
curl -X POST "http://localhost:8000/api/v1/tasks" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Implementar API",
       "description": "Criar endpoints REST para o sistema",
       "category": "Desenvolvimento",
       "priority": "HIGH",
       "due_date": "2024-12-31"
     }'
```

### Listar Tarefas com Filtros

```bash
# Todas as tarefas
curl "http://localhost:8000/api/v1/tasks"

# Filtrar por status
curl "http://localhost:8000/api/v1/tasks?status=PENDING"

# Filtrar por prioridade
curl "http://localhost:8000/api/v1/tasks?priority=HIGH"

# Filtrar por categoria
curl "http://localhost:8000/api/v1/tasks?category=Desenvolvimento"

# Com paginação
curl "http://localhost:8000/api/v1/tasks?page=1&page_size=5"
```

### Atualizar uma Tarefa

```bash
curl -X PUT "http://localhost:8000/api/v1/tasks/{task_id}" \
     -H "Content-Type: application/json" \
     -d '{
       "status": "IN_PROGRESS",
       "priority": "HIGH"
     }'
```

### Obter Estatísticas

```bash
curl "http://localhost:8000/api/v1/system/statistics"
```

## 📊 Estrutura de Resposta

### Resposta de Sucesso
```json
{
  "success": true,
  "message": "Operation completed successfully",
  "timestamp": "2024-01-15T10:30:00Z",
  "data": {...}
}
```

### Resposta de Lista
```json
{
  "tasks": [...],
  "total": 50,
  "page": 1,
  "page_size": 10,
  "total_pages": 5
}
```

### Resposta de Erro
```json
{
  "success": false,
  "message": "Error description",
  "error_code": "ERROR_CODE",
  "details": {...},
  "timestamp": "2024-01-15T10:30:00Z"
}
```

## 🎯 Modelos de Dados

### Task (Tarefa)
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "category": "string",
  "priority": "LOW|MEDIUM|HIGH",
  "status": "PENDING|IN_PROGRESS|COMPLETED|CANCELLED",
  "created_at": "datetime",
  "due_date": "date",
  "completed_at": "datetime"
}
```

### Enums

**Priority (Prioridade):**
- `LOW` - Baixa
- `MEDIUM` - Média  
- `HIGH` - Alta

**Status:**
- `PENDING` - Pendente
- `IN_PROGRESS` - Em Progresso
- `COMPLETED` - Concluída
- `CANCELLED` - Cancelada

## ⚙️ Configuração

A API pode ser configurada através de variáveis de ambiente. Veja `.env.example` para todas as opções disponíveis.

### Principais Configurações

```bash
# Servidor
API_HOST=localhost
API_PORT=8000
API_DEBUG=true

# CORS
API_ENABLE_CORS=true
API_CORS_ORIGINS=*

# Database
DATABASE_URL=sqlite:///tasks.db

# Logging
LOG_LEVEL=INFO
LOG_FILE_ENABLED=true
```

## 🔐 Segurança

### Middleware Implementados
- **CORS**: Configurável via variáveis de ambiente
- **Trusted Host**: Proteção contra ataques de header Host
- **Exception Handling**: Tratamento padronizado de erros

### Rate Limiting
```bash
API_RATE_LIMIT=60  # Requests per minute
```

## 📈 Monitoramento

### Health Check
```bash
curl "http://localhost:8000/api/v1/system/health"
```

### Logs
- Console: Logs coloridos no desenvolvimento
- Arquivo: Logs estruturados em `logs/app.log`
- Auditoria: Log de operações importantes

### Métricas
- Estatísticas do sistema disponíveis via API
- Informações de performance nos logs
- Health check com status do banco de dados

## 🧪 Testes

### Testar API Manualmente

1. **Verificar dependências:**
```bash
python api_server.py --check-deps
```

2. **Iniciar em modo desenvolvimento:**
```bash
python api_server.py
```

3. **Testar health check:**
```bash
curl "http://localhost:8000/api/v1/system/health"
```

### Executar Testes Automatizados
```bash
pytest tests/
```

## 🚀 Deploy

### Desenvolvimento
```bash
python api_server.py
```

### Produção
```bash
python api_server.py --prod --workers 4
```

Ou usando uvicorn:
```bash
uvicorn src.presentation.api.app:create_app --factory --host 0.0.0.0 --port 8000 --workers 4
```

## 🔧 Troubleshooting

### Problema: Dependências não instaladas
```bash
# Solução: Instalar dependências
pip install fastapi uvicorn[standard] pydantic
```

### Problema: Porta já em uso
```bash
# Solução: Usar porta diferente
python api_server.py --port 8001
```

### Problema: Erro de banco de dados
```bash
# Solução: Verificar health check
curl "http://localhost:8000/api/v1/system/health"
```

## 📚 Arquitetura

A API segue os princípios da Clean Architecture:

- **Domain**: Entidades e regras de negócio
- **Application**: Casos de uso e DTOs
- **Infrastructure**: Banco de dados, logging, configuração  
- **Presentation**: Controllers, modelos da API, routers

### Benefícios
- ✅ Testabilidade
- ✅ Manutenibilidade  
- ✅ Independência de frameworks
- ✅ Separação de responsabilidades
- ✅ Escalabilidade