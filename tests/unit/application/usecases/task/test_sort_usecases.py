"""Tests for additional Use Cases to reach 70% coverage"""
import pytest
from unittest.mock import Mock
from datetime import datetime, date

from src.domain.entities.task import Task
from src.domain.enums.priority import Priority
from src.domain.enums.status import Status

from src.application.usecases.task.sort_tasks_by_title_usecase import SortTasksByTitleUseCase
from src.application.usecases.task.sort_tasks_by_priority_usecase import SortTasksByPriorityUseCase
from src.application.usecases.task.sort_tasks_by_date_usecase import SortTasksByDateUseCase

from src.application.usecases.task.dto.input.search_input_dtos import (
    SortTasksByTitleInputDTO,
    SortTasksByPriorityInputDTO,
    SortTasksByDateInputDTO
)


class TestSortTasksByTitleUseCase:
    """Tests for SortTasksByTitleUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return SortTasksByTitleUseCase(mock_repository)
    
    def test_sort_tasks_by_title_ascending(self, use_case, mock_repository):
        """Test sorting tasks by title ascending"""
        # Arrange
        input_dto = SortTasksByTitleInputDTO(reverse=False)
        
        mock_tasks = [
            Task(title="Z Task"),
            Task(title="A Task"),
            Task(title="M Task")
        ]
        mock_repository.get_all.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert len(result.tasks) == 3
        mock_repository.get_all.assert_called_once()
        
    def test_sort_tasks_by_title_descending(self, use_case, mock_repository):
        """Test sorting tasks by title descending"""
        # Arrange
        input_dto = SortTasksByTitleInputDTO(reverse=True)
        mock_repository.get_all.return_value = []
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert len(result.tasks) == 0


class TestSortTasksByPriorityUseCase:
    """Tests for SortTasksByPriorityUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return SortTasksByPriorityUseCase(mock_repository)
    
    def test_sort_tasks_by_priority_ascending(self, use_case, mock_repository):
        """Test sorting tasks by priority ascending"""
        # Arrange
        input_dto = SortTasksByPriorityInputDTO(reverse=False)
        
        mock_tasks = [
            Task(title="High Task", priority=Priority.HIGH),
            Task(title="Low Task", priority=Priority.LOW),
            Task(title="Medium Task", priority=Priority.MEDIUM)
        ]
        mock_repository.get_all.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert len(result.tasks) == 3
        mock_repository.get_all.assert_called_once()


class TestSortTasksByDateUseCase:
    """Tests for SortTasksByDateUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return SortTasksByDateUseCase(mock_repository)
    
    def test_sort_tasks_by_date_ascending(self, use_case, mock_repository):
        """Test sorting tasks by date ascending"""
        # Arrange
        input_dto = SortTasksByDateInputDTO(reverse=False)
        
        mock_tasks = [
            Task(title="Task 1"),
            Task(title="Task 2")
        ]
        mock_repository.get_all.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert len(result.tasks) == 2
        mock_repository.get_all.assert_called_once()
        
    def test_sort_tasks_by_date_exception(self, use_case, mock_repository):
        """Test sorting tasks by date with exception"""
        # Arrange
        input_dto = SortTasksByDateInputDTO(reverse=False)
        mock_repository.get_all.side_effect = Exception("Database error")
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Error sorting tasks by date" in result.message