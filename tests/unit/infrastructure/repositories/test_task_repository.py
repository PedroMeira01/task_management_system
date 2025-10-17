"""
Tests for TaskRepository - Infrastructure Layer
"""
import pytest
import sys
import os
from unittest.mock import Mock, patch, MagicMock
from datetime import date, timedelta, datetime
from typing import List

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'src'))

from infrastructure.repositories.task_repository import TaskRepository
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from infrastructure.models.task_entity import TaskEntity


class TestTaskRepository:
    """
    Test suite for TaskRepository - Infrastructure Layer
    
    These tests focus on the repository implementation:
    - Database session management
    - Entity conversion logic
    - Query operations
    - Error handling
    """

    def setup_method(self):
        """Set up test dependencies and fixtures"""
        # Mock session factory to avoid real database connections
        self.mock_session_factory = Mock()
        self.mock_session = Mock()
        self.mock_session_factory.return_value = self.mock_session
        
        # Create repository with mocked session
        self.repository = TaskRepository(session_factory=self.mock_session_factory)
        
        # Create sample tasks for testing
        self.sample_task = Task(
            title="Test Task",
            description="Test Description",
            category="Test Category",
            priority=Priority.HIGH,
            due_date=date.today() + timedelta(days=1)
        )
        self.sample_task.id = "test-id-123"
        
        # Create sample entities (what comes from database)
        self.sample_entity = TaskEntity(
            id="entity-id-456",
            title="Entity Task",
            description="Entity Description",
            category="Work",
            priority=Priority.MEDIUM,
            status=Status.PENDING,
            created_at=datetime.now(),
            due_date=date.today() + timedelta(days=3)
        )

    # ===== SESSION MANAGEMENT TESTS =====

    def test_session_factory_injection(self):
        """Test that repository correctly uses injected session factory"""
        # Act
        repository = TaskRepository(self.mock_session_factory)
        
        # Assert
        assert repository._session_factory is self.mock_session_factory

    def test_get_session_calls_factory(self):
        """Test that _get_session calls the session factory"""
        # Act
        session = self.repository._get_session()
        
        # Assert
        assert session is self.mock_session
        self.mock_session_factory.assert_called_once()

    # ===== SAVE OPERATIONS TESTS =====

    def test_save_all_create_new_task_success(self):
        """Test saving new tasks successfully"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = None
        self.mock_session.commit.return_value = None
        tasks = [self.sample_task]
        
        # Act
        result = self.repository.save_all(tasks)
        
        # Assert
        assert result is True
        self.mock_session.add.assert_called_once()
        self.mock_session.commit.assert_called_once()
        
        # Verify the entity was created correctly
        added_entity = self.mock_session.add.call_args[0][0]
        assert isinstance(added_entity, TaskEntity)
        assert added_entity.id == self.sample_task.id
        assert added_entity.title == self.sample_task.title

    def test_save_all_update_existing_task_success(self):
        """Test updating existing tasks successfully"""
        # Arrange - simulate existing entity found
        existing_entity = Mock(spec=TaskEntity)
        self.mock_session.query.return_value.filter.return_value.first.return_value = existing_entity
        tasks = [self.sample_task]
        
        # Act
        result = self.repository.save_all(tasks)
        
        # Assert
        assert result is True
        # Should not add new entity, only update existing
        self.mock_session.add.assert_not_called()
        self.mock_session.commit.assert_called_once()
        
        # Verify existing entity was updated
        assert existing_entity.title == self.sample_task.title
        assert existing_entity.description == self.sample_task.description
        assert existing_entity.priority == self.sample_task.priority

    def test_save_all_multiple_tasks_success(self):
        """Test saving multiple tasks in batch"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = None
        task1 = Task("Task 1", "Desc 1", "Cat 1", Priority.LOW)
        task2 = Task("Task 2", "Desc 2", "Cat 2", Priority.HIGH)
        tasks = [task1, task2]
        
        # Act
        result = self.repository.save_all(tasks)
        
        # Assert
        assert result is True
        assert self.mock_session.add.call_count == 2
        self.mock_session.commit.assert_called_once()

    def test_save_all_database_exception(self):
        """Test save_all handling database exceptions"""
        # Arrange
        self.mock_session.commit.side_effect = Exception("Database error")
        tasks = [self.sample_task]
        
        # Act
        result = self.repository.save_all(tasks)
        
        # Assert
        assert result is False
        self.mock_session.rollback.assert_called_once()

    # ===== FIND OPERATIONS TESTS =====

    def test_find_by_id_found(self):
        """Test finding task by ID when it exists"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = self.sample_entity
        
        # Act
        result = self.repository.find_by_id("entity-id-456")
        
        # Assert
        assert result is not None
        assert isinstance(result, Task)
        assert result.id == self.sample_entity.id
        assert result.title == self.sample_entity.title

    def test_find_by_id_not_found(self):
        """Test finding task by ID when it doesn't exist"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = None
        
        # Act
        result = self.repository.find_by_id("non-existent-id")
        
        # Assert
        assert result is None

    def test_find_all_with_tasks(self):
        """Test finding all tasks when some exist"""
        # Arrange
        entities = [self.sample_entity, self.sample_entity]
        self.mock_session.query.return_value.all.return_value = entities
        
        # Act
        result = self.repository.find_all()
        
        # Assert
        assert len(result) == 2
        assert all(isinstance(task, Task) for task in result)

    def test_find_all_empty_result(self):
        """Test finding all tasks when none exist"""
        # Arrange
        self.mock_session.query.return_value.all.return_value = []
        
        # Act
        result = self.repository.find_all()
        
        # Assert
        assert result == []

    def test_exists_by_id_true(self):
        """Test checking existence when task exists"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.count.return_value = 1
        
        # Act
        result = self.repository.exists_by_id("existing-id")
        
        # Assert
        assert result is True
        
        # Verify query construction
        self.mock_session.query.assert_called_with(TaskEntity)
        self.mock_session.query.return_value.filter.assert_called()
        self.mock_session.query.return_value.filter.return_value.count.assert_called()

    def test_exists_by_id_false(self):
        """Test checking existence when task doesn't exist"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.count.return_value = 0
        
        # Act
        result = self.repository.exists_by_id("non-existent-id")
        
        # Assert
        assert result is False
        
        # Verify query construction
        self.mock_session.query.assert_called_with(TaskEntity)
        self.mock_session.query.return_value.filter.assert_called()
        self.mock_session.query.return_value.filter.return_value.count.assert_called()

    # ===== DELETE OPERATIONS TESTS =====

    def test_delete_by_id_success(self):
        """Test successful task deletion"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = self.sample_entity
        
        # Act
        result = self.repository.delete_by_id("entity-id-456")
        
        # Assert
        assert result is True
        self.mock_session.delete.assert_called_once_with(self.sample_entity)
        self.mock_session.commit.assert_called_once()

    def test_delete_by_id_not_found(self):
        """Test deleting non-existent task"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = None
        
        # Act
        result = self.repository.delete_by_id("non-existent-id")
        
        # Assert
        assert result is False
        self.mock_session.delete.assert_not_called()

    def test_delete_by_id_database_exception(self):
        """Test delete with database exception"""
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = self.sample_entity
        self.mock_session.delete.side_effect = Exception("Database error")
        
        # Act
        result = self.repository.delete_by_id("entity-id-456")
        
        # Assert
        assert result is False
        self.mock_session.rollback.assert_called_once()

    # ===== COUNT OPERATIONS TESTS =====

    def test_count_with_tasks(self):
        """Test counting tasks when some exist"""
        # Arrange
        self.mock_session.query.return_value.count.return_value = 5
        
        # Act
        result = self.repository.count()
        
        # Assert
        assert result == 5

    def test_count_no_tasks(self):
        """Test counting tasks when none exist"""
        # Arrange
        self.mock_session.query.return_value.count.return_value = 0
        
        # Act
        result = self.repository.count()
        
        # Assert
        assert result == 0

    # ===== SPECIALIZED FIND OPERATIONS TESTS =====

    def test_find_by_status(self):
        """Test finding tasks by status"""
        # Arrange
        entities = [self.sample_entity]
        self.mock_session.query.return_value.filter.return_value.all.return_value = entities
        
        # Act
        result = self.repository.find_by_status(Status.PENDING)
        
        # Assert
        assert len(result) == 1
        assert isinstance(result[0], Task)

    def test_find_by_priority(self):
        """Test finding tasks by priority"""
        # Arrange
        entities = [self.sample_entity]
        self.mock_session.query.return_value.filter.return_value.all.return_value = entities
        
        # Act
        result = self.repository.find_by_priority(Priority.MEDIUM)
        
        # Assert
        assert len(result) == 1
        assert isinstance(result[0], Task)

    def test_find_by_category(self):
        """Test finding tasks by category"""
        # Arrange
        entities = [self.sample_entity]
        self.mock_session.query.return_value.filter.return_value.all.return_value = entities
        
        # Act
        result = self.repository.find_by_category("Work")
        
        # Assert
        assert len(result) == 1
        assert isinstance(result[0], Task)

    def test_find_overdue_tasks(self):
        """Test finding overdue tasks"""
        # Arrange
        entities = [self.sample_entity]
        self.mock_session.query.return_value.filter.return_value.all.return_value = entities
        reference_date = date.today()
        
        # Act
        result = self.repository.find_overdue_tasks(reference_date)
        
        # Assert
        assert len(result) == 1
        assert isinstance(result[0], Task)

    def test_find_by_title_containing(self):
        """Test finding tasks by title substring"""
        # Arrange
        entities = [self.sample_entity]
        self.mock_session.query.return_value.filter.return_value.all.return_value = entities
        
        # Act
        result = self.repository.find_by_title_containing("Entity")
        
        # Assert
        assert len(result) == 1
        assert isinstance(result[0], Task)

    # ===== ENTITY CONVERSION TESTS =====

    def test_entity_to_task_conversion(self):
        """Test converting database entity to domain task"""
        # This tests the _entity_to_task method indirectly through find operations
        # Arrange
        self.mock_session.query.return_value.filter.return_value.first.return_value = self.sample_entity
        
        # Act
        result = self.repository.find_by_id("entity-id-456")
        
        # Assert - verify all properties are correctly mapped
        assert result.id == self.sample_entity.id
        assert result.title == self.sample_entity.title
        assert result.description == self.sample_entity.description
        assert result.category == self.sample_entity.category
        assert result.priority == self.sample_entity.priority
        assert result.status == self.sample_entity.status
        assert result.created_at == self.sample_entity.created_at
        assert result.due_date == self.sample_entity.due_date