"""
Testes unitários para o modelo Task
"""
import pytest
from datetime import datetime, date, timedelta
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from domain.exceptions.task_validation_error import TaskValidationError


class TestTaskModel:
    """Testes para a classe Task"""
    
    def test_create_valid_task(self):
        """Testa criação de uma tarefa válida"""
        task = Task(
            title="Teste",
            description="Descrição de teste",
            category="Teste",
            priority=Priority.HIGH
        )
        
        assert task.title == "Teste"
        assert task.description == "Descrição de teste"
        assert task.category == "Teste"
        assert task.priority == Priority.HIGH
        assert task.status == Status.PENDING
        assert task.created_at is not None
        assert task.completed_at is None
        assert task.id is not None
    
    def test_create_task_with_due_date(self):
        """Testa criação de tarefa com data de vencimento"""
        due_date = date.today() + timedelta(days=7)
        task = Task("Teste", due_date=due_date)
        
        assert task.due_date == due_date
        assert not task.is_overdue()
    
    def test_task_is_overdue(self):
        """Testa detecção de tarefa vencida"""
        past_date = date.today() - timedelta(days=1)
        task = Task("Teste Vencido", due_date=past_date)
        
        assert task.is_overdue()
    
    def test_task_not_overdue_when_completed(self):
        """Testa que tarefa completa não é considerada vencida"""
        past_date = date.today() - timedelta(days=1)
        task = Task("Teste Completo", due_date=past_date)
        task.status = Status.COMPLETED
        task.completed_at = datetime.now()
        
        assert not task.is_overdue()
    
    def test_change_status_to_completed(self):
        """Testa mudança de status para concluído"""
        task = Task("Teste")
        result = task.change_status(Status.COMPLETED)
        
        assert result is True
        assert task.status == Status.COMPLETED
        assert task.completed_at is not None
    
    def test_change_status_to_in_progress(self):
        """Testa mudança de status para em progresso"""
        task = Task("Teste")
        result = task.change_status(Status.IN_PROGRESS)
        
        assert result is True
        assert task.status == Status.IN_PROGRESS
        assert task.completed_at is None
    
    def test_change_status_completed_task_error(self):
        """Testa que não pode mudar status de tarefa completa"""
        from domain.exceptions.task_error import TaskError
        
        task = Task("Teste")
        task.change_status(Status.COMPLETED)
        
        # Tentar mudar de volta deve gerar erro
        with pytest.raises(TaskError, match="Cannot change status of completed task"):
            task.change_status(Status.PENDING)
    
    def test_invalid_title_empty(self):
        """Testa que título vazio gera erro"""
        with pytest.raises(TaskValidationError):
            Task("")
    
    def test_invalid_title_none(self):
        """Testa que título None gera erro"""
        with pytest.raises(TaskValidationError):
            Task(None)
    
    def test_invalid_title_too_long(self):
        """Testa que título muito longo gera erro"""
        long_title = "x" * 201  # Assumindo limite de 200 caracteres
        with pytest.raises(TaskValidationError):
            Task(long_title)
    
    def test_task_str_representation(self):
        """Testa representação string da tarefa"""
        task = Task("Teste", priority=Priority.HIGH)
        str_repr = str(task)
        
        assert "Teste" in str_repr
        assert "Pending" in str_repr  # Mostra o status, não a prioridade
    
    def test_task_equality(self):
        """Testa igualdade entre tarefas (baseada no ID)"""
        task1 = Task("Teste")
        task2 = Task("Outro Teste")
        
        # Criar uma terceira tarefa e definir o mesmo ID manualmente
        task3 = Task("Terceiro Teste")
        task3.id = task1.id  # Mesmo ID que task1
        
        assert task1 != task2  # IDs diferentes
        assert task1 == task3  # Mesmo ID
    
    def test_create_from_storage(self):
        """Testa criação de tarefa a partir de dados de armazenamento"""
        created_at = datetime(2023, 1, 1, 12, 0, 0)
        
        task = Task._create_from_storage(
            title="Teste Storage",
            description="Desc",
            category="Cat",
            priority=Priority.LOW
        )
        
        # Verificar que foi criada corretamente
        assert task.title == "Teste Storage"
        assert task.description == "Desc"
        assert task.category == "Cat"
        assert task.priority == Priority.LOW
        assert task.status == Status.PENDING  # Status padrão
        assert task.id is not None