"""Tests for Export and Reports Use Cases"""
import pytest
from unittest.mock import Mock, patch
from datetime import datetime, date
from uuid import uuid4

from src.domain.entities.task import Task
from src.domain.enums.priority import Priority
from src.domain.enums.status import Status

from src.application.usecases.task.generate_statistics_usecase import GenerateStatisticsUseCase
from src.application.usecases.task.list_tasks_usecase import ListTasksUseCase
from src.application.usecases.task.get_overdue_tasks_usecase import GetOverdueTasksUseCase

from src.application.usecases.task.dto.input.statistics_input_dtos import GenerateStatisticsInputDTO
from src.application.usecases.task.dto.input.task_input_dtos import ListTasksInputDTO
from src.application.usecases.task.dto.input.search_input_dtos import GetOverdueTasksInputDTO


class TestGenerateStatisticsUseCase:
    """Tests for GenerateStatisticsUseCase"""
    
    @pytest.fixture
    def use_case(self):
        return GenerateStatisticsUseCase()
    
    def test_generate_statistics_success(self, use_case):
        """Test successful statistics generation"""
        # Arrange
        tasks = [
            Task(title="Task 1", priority=Priority.HIGH, category="Work"),
            Task(title="Task 2", priority=Priority.MEDIUM, category="Personal"),
            Task(title="Task 3", priority=Priority.LOW, category="Work")
        ]
        # Mark first task as completed
        tasks[0].change_status(Status.COMPLETED)
        
        input_dto = GenerateStatisticsInputDTO(tasks=tasks)
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert result.total_tasks == 3
        assert "Estatísticas geradas para 3 tarefas" in result.message
        assert "Work" in result.category_count
        assert "Personal" in result.category_count
        assert result.category_count["Work"] == 2
        assert result.category_count["Personal"] == 1
        
    def test_generate_statistics_empty_list(self, use_case):
        """Test statistics generation with empty task list"""
        # Arrange
        input_dto = GenerateStatisticsInputDTO(tasks=[])
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert result.total_tasks == 0
        assert "Nenhuma tarefa disponível" in result.message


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
            Task(title="Task 2")
        ]
        mock_repository.load_all.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert len(result.tasks) == 2
        assert result.total_count == 2
        mock_repository.load_all.assert_called_once()
        
    def test_list_tasks_exception(self, use_case, mock_repository):
        """Test task listing with exception"""
        # Arrange
        input_dto = ListTasksInputDTO()
        mock_repository.get_all.side_effect = Exception("Database error")
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro ao carregar tarefas" in result.message


class TestGetOverdueTasksUseCase:
    """Tests for GetOverdueTasksUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return GetOverdueTasksUseCase(mock_repository)
    
    def test_get_overdue_tasks_success(self, use_case, mock_repository):
        """Test successful overdue task retrieval"""
        # Arrange
        input_dto = GetOverdueTasksInputDTO(reference_date=date.today())
        
        overdue_task = Task(title="Overdue Task", due_date=date(2023, 1, 1))
        mock_repository.find_overdue_tasks.return_value = [overdue_task]
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert len(result.tasks) == 1
        mock_repository.find_overdue_tasks.assert_called_once()
        
    def test_get_overdue_tasks_no_results(self, use_case, mock_repository):
        """Test overdue task retrieval with no results"""
        # Arrange
        input_dto = GetOverdueTasksInputDTO(reference_date=date.today())
        mock_repository.find_overdue_tasks.return_value = []
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert len(result.tasks) == 0
        assert "Nenhuma tarefa vencida encontrada" in result.message
        
    def test_get_overdue_tasks_exception(self, use_case, mock_repository):
        """Test overdue task retrieval with exception"""
        # Arrange
        input_dto = GetOverdueTasksInputDTO(reference_date=date.today())
        mock_repository.find_overdue_tasks.side_effect = Exception("Database error")
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro ao buscar" in result.message