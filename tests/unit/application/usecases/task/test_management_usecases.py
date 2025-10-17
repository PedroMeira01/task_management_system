"""Tests for Management Use Cases"""
import pytest
from unittest.mock import Mock
from datetime import datetime

from src.domain.entities.task import Task
from src.domain.enums.status import Status

from src.application.usecases.task.list_tasks_usecase import ListTasksUseCase
from src.application.usecases.task.mark_task_completed_usecase import MarkTaskCompletedUseCase
from src.application.usecases.task.get_task_count_usecase import GetTaskCountUseCase

from src.application.usecases.task.dto.input.task_input_dtos import (
    ListTasksInputDTO,
    MarkTaskCompletedInputDTO
)


class TestListTasksUseCase:
    """Tests for ListTasksUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return ListTasksUseCase(mock_repository)
    
    def test_list_tasks_success(self, use_case, mock_repository):
        """Test successful task listing"""
        # Arrange
        input_dto = ListTasksInputDTO()
        
        mock_tasks = [
            Task(title="Task 1"),
            Task(title="Task 2"),
            Task(title="Task 3")
        ]
        mock_repository.load_all.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "Carregadas 3 tarefas com sucesso" in result.message
        assert len(result.tasks) == 3
        assert result.total_count == 3
        mock_repository.load_all.assert_called_once()
        
    def test_list_tasks_empty(self, use_case, mock_repository):
        """Test listing tasks when no tasks exist"""
        # Arrange
        input_dto = ListTasksInputDTO()
        mock_repository.load_all.return_value = []
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "Carregadas 0 tarefas com sucesso" in result.message
        assert len(result.tasks) == 0
        assert result.total_count == 0


class TestMarkTaskCompletedUseCase:
    """Tests for MarkTaskCompletedUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return MarkTaskCompletedUseCase(mock_repository)
    
    def test_mark_task_completed_success(self, use_case, mock_repository):
        """Test successful task completion"""
        # Arrange
        task_id = "123"
        input_dto = MarkTaskCompletedInputDTO(task_id=task_id)
        
        mock_task = Task(title="Test Task")
        mock_task.id = task_id
        mock_repository.get_by_id.return_value = mock_task
        mock_repository.save_all.return_value = True
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "marcada como concluída" in result.message
        assert result.task is not None
        mock_repository.get_by_id.assert_called_once_with(task_id)
        mock_repository.save_all.assert_called_once()
        
    def test_mark_task_completed_not_found(self, use_case, mock_repository):
        """Test marking non-existent task as completed"""
        # Arrange
        task_id = "nonexistent"
        input_dto = MarkTaskCompletedInputDTO(task_id=task_id)
        mock_repository.get_by_id.return_value = None
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "não encontrada" in result.message
        assert result.task is None


class TestGetTaskCountUseCase:
    """Tests for GetTaskCountUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return GetTaskCountUseCase(mock_repository)
    
    def test_get_task_count_success(self, use_case, mock_repository):
        """Test successful task count retrieval"""
        # Arrange
        mock_repository.count_all.return_value = 42
        
        from src.application.usecases.task.get_task_count_usecase import GetTaskCountInputDTO
        input_dto = GetTaskCountInputDTO()

        # Act
        result = use_case.execute(input_dto)        # Assert
        assert result.success is True
        assert result.count == 42
        mock_repository.count_all.assert_called_once()
        
    def test_get_task_count_exception(self, use_case, mock_repository):
        """Test task count with exception"""
        # Arrange
        mock_repository.count_all.side_effect = Exception("Database error")
        
        from src.application.usecases.task.get_task_count_usecase import GetTaskCountInputDTO
        input_dto = GetTaskCountInputDTO()
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Error getting task count" in result.message