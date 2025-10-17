"""
Configurações compartilhadas para todos os testes
"""
import pytest
import sys
import os
from pathlib import Path

# Adicionar src ao PYTHONPATH para imports
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

from infrastructure.punq_container import ServiceContainer
from infrastructure.usecase_container import UseCaseContainer
from infrastructure.database import init_database
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from datetime import datetime, date


@pytest.fixture
def clean_database():
    """Fixture que fornece um banco de dados limpo para cada teste"""
    # Usar banco em memória para testes
    db = init_database("sqlite:///:memory:")
    yield db
    # Cleanup automático (banco em memória é destruído)


@pytest.fixture
def service_container():
    """Fixture que fornece um container de serviços configurado para testes"""
    container = ServiceContainer("sqlite:///:memory:")
    return container


@pytest.fixture
def usecase_container():
    """Fixture que fornece um container de use cases configurado para testes"""
    container = UseCaseContainer("sqlite:///:memory:")
    return container


@pytest.fixture
def sample_task():
    """Fixture que fornece uma tarefa de exemplo para testes"""
    return Task(
        title="Tarefa de Teste",
        description="Descrição da tarefa de teste",
        category="Teste",
        priority=Priority.MEDIUM,
        due_date=date.today()
    )


@pytest.fixture
def multiple_tasks():
    """Fixture que fornece múltiplas tarefas para testes"""
    tasks = [
        Task("Tarefa 1", "Descrição 1", "Categoria A", Priority.HIGH),
        Task("Tarefa 2", "Descrição 2", "Categoria B", Priority.LOW),
        Task("Tarefa 3", "Descrição 3", "Categoria A", Priority.MEDIUM),
    ]
    # Definir algumas como concluídas
    tasks[1].status = Status.COMPLETED
    tasks[1].completed_at = datetime.now()
    return tasks


@pytest.fixture
def task_repository(service_container):
    """Fixture que fornece um repositório configurado"""
    return service_container.get_repository()