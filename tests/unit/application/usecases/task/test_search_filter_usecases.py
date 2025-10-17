"""Tests for Search and Filter Use Cases"""
import pytest
from unittest.mock import Mock
from datetime import datetime

from src.domain.entities.task import Task
from src.domain.enums.priority import Priority

from src.application.usecases.task.filter_tasks_by_category_usecase import FilterTasksByCategoryUseCase
from src.application.usecases.task.filter_tasks_by_priority_usecase import FilterTasksByPriorityUseCase
from src.application.usecases.task.search_tasks_by_title_usecase import SearchTasksByTitleUseCase

from src.application.usecases.task.dto.input.search_input_dtos import (
    FilterTasksByCategoryInputDTO,
    FilterTasksByPriorityInputDTO,
    SearchTasksByTitleInputDTO
)


class TestFilterTasksByCategoryUseCase:
    """Tests for FilterTasksByCategoryUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return FilterTasksByCategoryUseCase(mock_repository)
    
    def test_filter_by_category_success(self, use_case, mock_repository):
        """Test successful filtering by category"""
        # Arrange
        input_dto = FilterTasksByCategoryInputDTO(category="Work")
        
        mock_tasks = [
            Task(title="Task 1", category="Work"),
            Task(title="Task 2", category="Work")
        ]
        mock_repository.find_by_category.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "Encontradas 2 tarefa(s)" in result.message
        assert len(result.tasks) == 2
        assert result.search_criteria == "categoria = Work"
        mock_repository.find_by_category.assert_called_once_with("Work")
    
    def test_filter_by_category_no_results(self, use_case, mock_repository):
        """Test filtering by category with no results"""
        # Arrange
        input_dto = FilterTasksByCategoryInputDTO(category="NonExistent")
        mock_repository.find_by_category.return_value = []
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "Encontradas 0 tarefa(s)" in result.message
        assert len(result.tasks) == 0
        
    def test_filter_by_category_exception(self, use_case, mock_repository):
        """Test filtering by category with exception"""
        # Arrange
        input_dto = FilterTasksByCategoryInputDTO(category="Work")
        mock_repository.find_by_category.side_effect = Exception("Database error")
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro ao filtrar tarefas por categoria" in result.message


class TestFilterTasksByPriorityUseCase:
    """Tests for FilterTasksByPriorityUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return FilterTasksByPriorityUseCase(mock_repository)
    
    def test_filter_by_priority_success(self, use_case, mock_repository):
        """Test successful filtering by priority"""
        # Arrange
        input_dto = FilterTasksByPriorityInputDTO(priority=Priority.HIGH)
        
        mock_tasks = [Task(title="Important Task", priority=Priority.HIGH)]
        mock_repository.find_by_priority.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "Encontradas 1 tarefa(s)" in result.message
        assert len(result.tasks) == 1
        mock_repository.find_by_priority.assert_called_once_with(Priority.HIGH)


class TestSearchTasksByTitleUseCase:
    """Tests for SearchTasksByTitleUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return SearchTasksByTitleUseCase(mock_repository)
    
    def test_search_by_title_success(self, use_case, mock_repository):
        """Test successful search by title"""
        # Arrange
        input_dto = SearchTasksByTitleInputDTO(search_term="test")
        
        mock_tasks = [
            Task(title="Test Task 1"),
            Task(title="Another Test")
        ]
        mock_repository.find_by_title_containing.return_value = mock_tasks
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "Encontradas 2 tarefa(s)" in result.message
        assert len(result.tasks) == 2
        mock_repository.find_by_title_containing.assert_called_once_with("test")
        
    def test_search_by_title_no_results(self, use_case, mock_repository):
        """Test search by title with no results"""
        # Arrange
        input_dto = SearchTasksByTitleInputDTO(search_term="nonexistent")
        mock_repository.find_by_title_containing.return_value = []
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "Encontradas 0 tarefa(s)" in result.message
        assert len(result.tasks) == 0
        
    def test_search_by_title_exception(self, use_case, mock_repository):
        """Test search by title with exception"""
        # Arrange
        input_dto = SearchTasksByTitleInputDTO(search_term="test")
        mock_repository.find_by_title_containing.side_effect = Exception("Database error")
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro ao buscar tarefas" in result.message