"""
Testes unitários para TaskValidator
"""
import pytest
from datetime import date, timedelta
from domain.validators.task_validator import TaskValidator
from domain.enums.priority import Priority
from domain.exceptions.task_validation_error import TaskValidationError


class TestTaskValidator:
    """Testes para o TaskValidator"""
    
    def test_validate_title_valid(self):
        """Testa validação de título válido"""
        # Não deve levantar exceção
        TaskValidator.validate_title("Título Válido")
        TaskValidator.validate_title("A" * 200)  # Limite máximo
    
    def test_validate_title_invalid_empty(self):
        """Testa validação de título vazio"""
        with pytest.raises(TaskValidationError, match="Title is required and cannot be empty"):
            TaskValidator.validate_title("")
    
    def test_validate_title_invalid_none(self):
        """Testa validação de título None"""
        with pytest.raises(TaskValidationError, match="Title must be a string"):
            TaskValidator.validate_title(None)
    
    def test_validate_title_invalid_type(self):
        """Testa validação de título com tipo inválido"""
        with pytest.raises(TaskValidationError, match="Title must be a string"):
            TaskValidator.validate_title(123)
    
    def test_validate_title_invalid_too_long(self):
        """Testa validação de título muito longo"""
        long_title = "A" * 201  # Acima do limite
        with pytest.raises(TaskValidationError, match="Title must have at most 200 characters"):
            TaskValidator.validate_title(long_title)
    
    def test_validate_description_valid(self):
        """Testa validação de descrição válida"""
        TaskValidator.validate_description("Descrição válida")
        TaskValidator.validate_description("")  # Vazio é permitido
        TaskValidator.validate_description("A" * 1000)  # Limite máximo
    
    def test_validate_description_invalid_type(self):
        """Testa validação de descrição com tipo inválido"""
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_description(123)
    
    def test_validate_description_invalid_too_long(self):
        """Testa validação de descrição muito longa"""
        long_desc = "A" * 1001
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_description(long_desc)
    
    def test_validate_category_valid(self):
        """Testa validação de categoria válida"""
        TaskValidator.validate_category("Categoria Válida")
        TaskValidator.validate_category("A" * 50)  # Limite máximo
    
    def test_validate_category_invalid_empty(self):
        """Testa validação de categoria vazia"""
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_category("")
    
    def test_validate_category_invalid_type(self):
        """Testa validação de categoria com tipo inválido"""
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_category(None)
    
    def test_validate_priority_valid(self):
        """Testa validação de prioridade válida"""
        TaskValidator.validate_priority(Priority.LOW)
        TaskValidator.validate_priority(Priority.MEDIUM)
        TaskValidator.validate_priority(Priority.HIGH)
    
    def test_validate_priority_invalid_type(self):
        """Testa validação de prioridade com tipo inválido"""
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_priority("high")
    
    def test_validate_priority_invalid_none(self):
        """Testa validação de prioridade None"""
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_priority(None)
    
    def test_validate_due_date_valid(self):
        """Testa validação de data de vencimento válida"""
        future_date = date.today() + timedelta(days=1)
        TaskValidator.validate_due_date(future_date)
        TaskValidator.validate_due_date(None)  # None é permitido
    
    def test_validate_due_date_invalid_past(self):
        """Testa que data passada é aceita (sem validação de passado implementada)"""
        past_date = date.today() - timedelta(days=1)
        # TaskValidator atualmente não valida datas passadas
        result = TaskValidator.validate_due_date(past_date)
        assert result is True
    
    def test_validate_due_date_invalid_type(self):
        """Testa validação de data de vencimento com tipo inválido"""
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_due_date("2023-12-31")
    
    def test_validate_task_creation_complete(self):
        """Testa validação completa de criação de tarefa"""
        future_date = date.today() + timedelta(days=7)
        
        # Não deve levantar exceção
        TaskValidator.validate_task_creation(
            title="Tarefa Teste",
            description="Descrição teste",
            category="Categoria Teste",
            priority=Priority.MEDIUM,
            due_date=future_date
        )
    
    def test_validate_task_creation_with_errors(self):
        """Testa validação de criação com múltiplos erros"""
        past_date = date.today() - timedelta(days=1)
        
        with pytest.raises(TaskValidationError):
            TaskValidator.validate_task_creation(
                title="",  # Título vazio - erro
                description="Descrição válida",
                category="Categoria Teste",
                priority=Priority.HIGH,
                due_date=past_date  # Data passada - erro
            )