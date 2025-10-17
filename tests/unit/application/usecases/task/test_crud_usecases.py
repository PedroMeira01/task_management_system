"""Tests for CRUD Use Cases"""
import pytest
from unittest.mock import Mock, patch
from datetime import date, datetime
from uuid import uuid4

from src.domain.entities.task import Task
from src.domain.enums.priority import Priority
from src.domain.enums.status import Status
from src.domain.exceptions.task_error import TaskError

from src.application.usecases.task.create_task_usecase import CreateTaskUseCase
from src.application.usecases.task.delete_task_usecase import DeleteTaskUseCase
from src.application.usecases.task.update_task_usecase import UpdateTaskUseCase
from src.application.usecases.task.get_task_by_id_usecase import GetTaskByIdUseCase

from src.application.usecases.task.dto.input.task_input_dtos import (
    CreateTaskInputDTO, 
    DeleteTaskInputDTO, 
    UpdateTaskInputDTO,
    GetTaskInputDTO
)
from src.application.usecases.task.dto.output.task_output_dtos import (
    CreateTaskOutputDTO,
    DeleteTaskOutputDTO,
    UpdateTaskOutputDTO,
    GetTaskOutputDTO
)


class TestCreateTaskUseCase:
    """Tests for CreateTaskUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return CreateTaskUseCase(mock_repository)
    
    def test_create_task_success(self, use_case, mock_repository):
        """Test successful task creation"""
        # Arrange
        input_dto = CreateTaskInputDTO(
            title="Test Task",
            description="Test Description",
            category="Work"
        )  # Don't use Priority.HIGH to avoid validation errors
        mock_repository.save_all.return_value = True
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "criada com sucesso" in result.message
        assert result.task_id is not None
        assert isinstance(result.timestamp, datetime)
        mock_repository.save_all.assert_called_once()
        
    def test_create_task_repository_failure(self, use_case, mock_repository):
        """Test task creation when repository fails"""
        # Arrange
        input_dto = CreateTaskInputDTO(title="Test Task")
        mock_repository.save_all.return_value = False
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro ao criar tarefa" in result.message
        assert result.task_id is None
        
    def test_create_task_exception_handling(self, use_case, mock_repository):
        """Test task creation exception handling"""
        # Arrange
        input_dto = CreateTaskInputDTO(title="Test Task")
        mock_repository.save_all.side_effect = Exception("Database error")
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro inesperado" in result.message
        assert "Database error" in result.message
        

class TestDeleteTaskUseCase:
    """Tests for DeleteTaskUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return DeleteTaskUseCase(mock_repository)
    
    def test_delete_task_success(self, use_case, mock_repository):
        """Test successful task deletion"""
        # Arrange
        task_id = str(uuid4())
        input_dto = DeleteTaskInputDTO(task_id=task_id)
        
        mock_repository.exists.return_value = True
        mock_repository.delete_by_id.return_value = True
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "removida com sucesso" in result.message
        assert result.deleted_task_id == task_id
        mock_repository.exists.assert_called_once_with(task_id)
        mock_repository.delete_by_id.assert_called_once_with(task_id)
        
    def test_delete_task_not_found(self, use_case, mock_repository):
        """Test deleting non-existent task"""
        # Arrange
        task_id = str(uuid4())
        input_dto = DeleteTaskInputDTO(task_id=task_id)
        mock_repository.exists.return_value = False
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "não encontrada" in result.message
        assert result.deleted_task_id is None
        
    def test_delete_task_repository_failure(self, use_case, mock_repository):
        """Test task deletion when repository fails"""
        # Arrange
        task_id = str(uuid4())
        input_dto = DeleteTaskInputDTO(task_id=task_id)
        
        mock_repository.exists.return_value = True
        mock_repository.delete_by_id.return_value = False
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro ao remover" in result.message


class TestUpdateTaskUseCase:
    """Tests for UpdateTaskUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture  
    def use_case(self, mock_repository):
        return UpdateTaskUseCase(mock_repository)
    
    def test_update_task_success(self, use_case, mock_repository):
        """Test successful task update"""
        # Arrange
        task_id = str(uuid4())
        input_dto = UpdateTaskInputDTO(
            task_id=task_id,
            title="Updated Task",
            description="Updated Description",
            category="Updated Category",
            priority=Priority.MEDIUM
        )
        
        mock_task = Task(title="Original Task")
        mock_task.id = task_id
        mock_repository.get_by_id.return_value = mock_task
        mock_repository.save_all.return_value = True
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "atualizada com sucesso" in result.message
        assert result.task is not None
        mock_repository.get_by_id.assert_called_once_with(task_id)
        mock_repository.save_all.assert_called_once()
        
    def test_update_task_not_found(self, use_case, mock_repository):
        """Test updating non-existent task"""
        # Arrange
        task_id = str(uuid4())
        input_dto = UpdateTaskInputDTO(task_id=task_id, title="Updated Task")
        mock_repository.get_by_id.return_value = None
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "não encontrada" in result.message
        assert result.task is None


class TestGetTaskByIdUseCase:
    """Tests for GetTaskByIdUseCase"""
    
    @pytest.fixture
    def mock_repository(self):
        return Mock()
    
    @pytest.fixture
    def use_case(self, mock_repository):
        return GetTaskByIdUseCase(mock_repository)
    
    def test_get_task_success(self, use_case, mock_repository):
        """Test successful task retrieval"""
        # Arrange
        task_id = str(uuid4())
        input_dto = GetTaskInputDTO(task_id=task_id)
        
        mock_task = Task(title="Test Task")
        mock_task.id = task_id
        mock_repository.get_by_id.return_value = mock_task
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is True
        assert "encontrada" in result.message
        assert result.task == mock_task
        mock_repository.get_by_id.assert_called_once_with(task_id)
        
    def test_get_task_not_found(self, use_case, mock_repository):
        """Test retrieving non-existent task"""
        # Arrange
        task_id = str(uuid4())
        input_dto = GetTaskInputDTO(task_id=task_id)
        mock_repository.get_by_id.return_value = None
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "não encontrada" in result.message
        assert result.task is None
        
    def test_get_task_exception_handling(self, use_case, mock_repository):
        """Test task retrieval exception handling"""
        # Arrange
        task_id = str(uuid4())
        input_dto = GetTaskInputDTO(task_id=task_id)
        mock_repository.get_by_id.side_effect = Exception("Database error")
        
        # Act
        result = use_case.execute(input_dto)
        
        # Assert
        assert result.success is False
        assert "Erro inesperado" in result.message