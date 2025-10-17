"""
Tests for Repository Interfaces
"""
import pytest
import sys
import os
from abc import ABC
from datetime import date
from unittest.mock import Mock

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'src'))

from domain.contracts.base_repository_interface import BaseRepositoryInterface
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status


class MockEntity:
    """Mock entity for testing BaseRepositoryInterface"""
    def __init__(self, id, name):
        self.id = id
        self.name = name


class ConcreteRepository(BaseRepositoryInterface[MockEntity]):
    """Concrete implementation for testing abstract BaseRepositoryInterface"""
    
    def __init__(self):
        self._entities = {}
        self._id_counter = 1
    
    def save(self, entity: MockEntity) -> bool:
        self._entities[entity.id] = entity
        return True
    
    def save_all(self, entities) -> bool:
        for entity in entities:
            self._entities[entity.id] = entity
        return True
    
    def find_by_id(self, entity_id: str):
        return self._entities.get(entity_id)
    
    def find_all(self):
        return list(self._entities.values())
    
    def exists_by_id(self, entity_id: str) -> bool:
        return entity_id in self._entities
    
    def delete_by_id(self, entity_id: str) -> bool:
        if entity_id in self._entities:
            del self._entities[entity_id]
            return True
        return False
    
    def count(self) -> int:
        return len(self._entities)


class ConcreteTaskRepository(TaskRepositoryInterface):
    """Concrete implementation for testing TaskRepositoryInterface"""
    
    def __init__(self):
        self._tasks = {}
    
    # Base repository methods
    def save(self, entity: Task) -> bool:
        self._tasks[entity.id] = entity
        return True
    
    def save_all(self, entities) -> bool:
        for entity in entities:
            self._tasks[entity.id] = entity
        return True
    
    def find_by_id(self, entity_id: str):
        return self._tasks.get(entity_id)
    
    def find_all(self):
        return list(self._tasks.values())
    
    def exists_by_id(self, entity_id: str) -> bool:
        return entity_id in self._tasks
    
    def delete_by_id(self, entity_id: str) -> bool:
        if entity_id in self._tasks:
            del self._tasks[entity_id]
            return True
        return False
    
    def count(self) -> int:
        return len(self._tasks)
    
    # Task-specific methods
    def find_by_category(self, category: str):
        return [task for task in self._tasks.values() if task.category == category]
    
    def find_by_status(self, status: Status):
        return [task for task in self._tasks.values() if task.status == status]
    
    def find_by_priority(self, priority: Priority):
        return [task for task in self._tasks.values() if task.priority == priority]
    
    def find_overdue_tasks(self, reference_date: date):
        return [task for task in self._tasks.values() 
                if task.due_date and task.due_date < reference_date and task.status != Status.COMPLETED]
    
    def find_by_title_containing(self, title_part: str):
        return [task for task in self._tasks.values() if title_part.lower() in task.title.lower()]
    
    def search_tasks(self, query: str):
        query_lower = query.lower()
        return [task for task in self._tasks.values() 
                if query_lower in task.title.lower() or query_lower in task.description.lower()]
    
    def get_tasks_by_date_range(self, start_date: date, end_date: date):
        return [task for task in self._tasks.values() 
                if task.due_date and start_date <= task.due_date <= end_date]
    
    def create_backup(self) -> bool:
        return len(self._tasks) > 0  # Simulate backup creation


class TestBaseRepositoryInterface:
    """Test cases for BaseRepositoryInterface"""

    def test_abstract_nature(self):
        """Test that BaseRepositoryInterface cannot be instantiated directly"""
        with pytest.raises(TypeError):
            BaseRepositoryInterface()

    def test_concrete_implementation_works(self):
        """Test that concrete implementation can be instantiated and used"""
        repo = ConcreteRepository()
        entity = MockEntity("1", "Test Entity")
        
        # Test basic operations
        assert repo.save(entity) is True
        assert repo.exists_by_id("1") is True
        assert repo.find_by_id("1") == entity
        assert repo.count() == 1

    def test_save_method_signature(self):
        """Test that save method has correct signature"""
        repo = ConcreteRepository()
        entity = MockEntity("test-id", "Test")
        
        result = repo.save(entity)
        assert isinstance(result, bool)
        assert result is True

    def test_save_all_method_signature(self):
        """Test that save_all method has correct signature"""
        repo = ConcreteRepository()
        entities = [MockEntity("1", "One"), MockEntity("2", "Two")]
        
        result = repo.save_all(entities)
        assert isinstance(result, bool)
        assert result is True
        assert repo.count() == 2

    def test_find_by_id_method_signature(self):
        """Test that find_by_id method has correct signature"""
        repo = ConcreteRepository()
        entity = MockEntity("find-test", "Find Test")
        repo.save(entity)
        
        result = repo.find_by_id("find-test")
        assert result == entity
        
        # Test not found
        result = repo.find_by_id("nonexistent")
        assert result is None

    def test_find_all_method_signature(self):
        """Test that find_all method has correct signature"""
        repo = ConcreteRepository()
        entities = [MockEntity("1", "One"), MockEntity("2", "Two")]
        repo.save_all(entities)
        
        result = repo.find_all()
        assert isinstance(result, list)
        assert len(result) == 2

    def test_exists_by_id_method_signature(self):
        """Test that exists_by_id method has correct signature"""
        repo = ConcreteRepository()
        entity = MockEntity("exists-test", "Exists Test")
        repo.save(entity)
        
        assert repo.exists_by_id("exists-test") is True
        assert repo.exists_by_id("nonexistent") is False

    def test_delete_by_id_method_signature(self):
        """Test that delete_by_id method has correct signature"""
        repo = ConcreteRepository()
        entity = MockEntity("delete-test", "Delete Test")
        repo.save(entity)
        
        result = repo.delete_by_id("delete-test")
        assert isinstance(result, bool)
        assert result is True
        assert not repo.exists_by_id("delete-test")
        
        # Test delete nonexistent
        result = repo.delete_by_id("nonexistent")
        assert result is False

    def test_count_method_signature(self):
        """Test that count method has correct signature"""
        repo = ConcreteRepository()
        
        assert repo.count() == 0
        
        repo.save(MockEntity("1", "One"))
        assert repo.count() == 1
        
        repo.save_all([MockEntity("2", "Two"), MockEntity("3", "Three")])
        assert repo.count() == 3


class TestTaskRepositoryInterface:
    """Test cases for TaskRepositoryInterface"""

    def setup_method(self):
        """Set up test fixtures"""
        self.repo = ConcreteTaskRepository()
        self.tasks = [
            Task("Task 1", "Description 1", "Work", Priority.HIGH, date(2025, 1, 15)),
            Task("Task 2", "Description 2", "Personal", Priority.MEDIUM, date(2025, 1, 20)),
            Task("Overdue Task", "Overdue desc", "Work", Priority.LOW, date(2024, 12, 31))
        ]
        
        # Set the second task as completed using proper method
        self.tasks[1].change_status(Status.COMPLETED)
        
        # Save tasks to repository
        self.repo.save_all(self.tasks)

    def test_abstract_nature(self):
        """Test that TaskRepositoryInterface cannot be instantiated directly"""
        with pytest.raises(TypeError):
            TaskRepositoryInterface()

    def test_inherits_from_base_repository(self):
        """Test that TaskRepositoryInterface inherits from BaseRepositoryInterface"""
        assert issubclass(TaskRepositoryInterface, BaseRepositoryInterface)

    def test_find_by_category(self):
        """Test find_by_category method"""
        work_tasks = self.repo.find_by_category("Work")
        assert len(work_tasks) == 2
        assert all(task.category == "Work" for task in work_tasks)

    def test_find_by_status(self):
        """Test find_by_status method"""
        pending_tasks = self.repo.find_by_status(Status.PENDING)
        assert len(pending_tasks) == 2  # 2 tasks remain pending (tasks[0] and tasks[2])
        
        completed_tasks = self.repo.find_by_status(Status.COMPLETED)
        assert len(completed_tasks) == 1  # tasks[1] was set to completed

    def test_find_by_priority(self):
        """Test find_by_priority method"""
        high_priority = self.repo.find_by_priority(Priority.HIGH)
        assert len(high_priority) == 1
        assert high_priority[0].priority == Priority.HIGH

    def test_find_overdue_tasks(self):
        """Test find_overdue_tasks method"""
        reference_date = date(2025, 1, 10)
        overdue = self.repo.find_overdue_tasks(reference_date)
        assert len(overdue) == 1
        assert overdue[0].title == "Overdue Task"

    def test_find_by_title_containing(self):
        """Test find_by_title_containing method"""
        tasks = self.repo.find_by_title_containing("Task")
        assert len(tasks) == 3
        
        tasks = self.repo.find_by_title_containing("Overdue")
        assert len(tasks) == 1
        assert tasks[0].title == "Overdue Task"

    def test_search_tasks(self):
        """Test search_tasks method"""
        # Search by title
        tasks = self.repo.search_tasks("Task 1")
        assert len(tasks) == 1
        
        # Search by description
        tasks = self.repo.search_tasks("Description")
        assert len(tasks) == 2

    def test_get_tasks_by_date_range(self):
        """Test get_tasks_by_date_range method"""
        start_date = date(2025, 1, 1)
        end_date = date(2025, 1, 31)
        
        tasks = self.repo.get_tasks_by_date_range(start_date, end_date)
        assert len(tasks) == 2  # Tasks with due dates in January 2025

    def test_create_backup(self):
        """Test create_backup method"""
        result = self.repo.create_backup()
        assert isinstance(result, bool)
        assert result is True  # Has tasks to backup

    def test_all_abstract_methods_implemented(self):
        """Test that all abstract methods are properly implemented"""
        # This test ensures we can instantiate the concrete class
        repo = ConcreteTaskRepository()
        assert repo is not None
        
        # Test that all required methods exist
        methods = [
            'save', 'save_all', 'find_by_id', 'find_all', 'exists_by_id', 'delete_by_id', 'count',
            'find_by_category', 'find_by_status', 'find_by_priority', 'find_overdue_tasks',
            'find_by_title_containing', 'search_tasks', 'get_tasks_by_date_range', 'create_backup'
        ]
        
        for method in methods:
            assert hasattr(repo, method)
            assert callable(getattr(repo, method))

    def test_abstract_task_repository_alias(self):
        """Test that AbstractTaskRepository is an alias for TaskRepositoryInterface"""
        from domain.contracts.task_repository_interface import AbstractTaskRepository
        assert AbstractTaskRepository is TaskRepositoryInterface