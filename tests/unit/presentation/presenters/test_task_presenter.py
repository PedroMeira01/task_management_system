"""
Tests for TaskPresenter

This module contains comprehensive unit tests for the TaskPresenter class,
ensuring proper task conversion, formatting, and error handling.
"""

import sys
import os
import pytest
from datetime import datetime, date
from unittest.mock import Mock, patch

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..', 'src'))

from presentation.presenters.task_presenter import TaskPresenter
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from domain.exceptions.task_validation_error import TaskValidationError


class TestTaskPresenter:
    """Test cases for TaskPresenter"""

    def setup_method(self):
        """Set up test fixtures before each test method"""
        self.presenter = TaskPresenter()
        
        # Create sample task for testing
        self.sample_task = Task(
            title="Test Task",
            description="Test Description", 
            category="Test Category",
            priority=Priority.MEDIUM,
            due_date=date(2024, 12, 31)
        )
        
        # Mock datetime for consistent testing
        self.mock_datetime = datetime(2024, 1, 15, 10, 30, 45)

    # ===== TO_DICT CONVERSION TESTS =====

    def test_to_dict_complete_task(self):
        """Test converting complete task to dictionary"""
        # Arrange - task with all fields populated
        task = Task(
            title="Complete Task",
            description="Full description",
            category="Work",
            priority=Priority.HIGH,
            due_date=date(2024, 12, 25)
        )
        task.change_status(Status.COMPLETED)
        
        # Act
        result = self.presenter.to_dict(task)
        
        # Assert
        assert isinstance(result, dict)
        assert result['id'] == task.id
        assert result['title'] == "Complete Task"
        assert result['description'] == "Full description"
        assert result['category'] == "Work"
        assert result['priority'] == Priority.HIGH.value
        assert result['status'] == Status.COMPLETED.value
        assert result['created_at'] == task.created_at.isoformat()
        assert result['due_date'] == "2024-12-25"
        assert result['completed_at'] is not None

    def test_to_dict_minimal_task(self):
        """Test converting task with minimal required fields"""
        # Arrange - task with only required fields
        task = Task(
            title="Minimal Task",
            description="",
            category="General"
        )
        
        # Act
        result = self.presenter.to_dict(task)
        
        # Assert
        assert result['title'] == "Minimal Task"
        assert result['description'] == ""
        assert result['category'] == "General"
        assert result['priority'] == Priority.MEDIUM.value  # default priority
        assert result['status'] == Status.PENDING.value    # default status
        assert result['due_date'] is None
        assert result['completed_at'] is None

    def test_to_dict_task_without_due_date(self):
        """Test converting task without due date"""
        # Arrange
        task = Task(
            title="No Due Date Task",
            description="Task without due date",
            category="Personal"
        )
        
        # Act
        result = self.presenter.to_dict(task)
        
        # Assert
        assert result['due_date'] is None
        assert 'due_date' in result  # Key exists but value is None

    def test_to_dict_task_different_priorities(self):
        """Test to_dict with different priority levels"""
        priorities_to_test = [Priority.LOW, Priority.MEDIUM, Priority.HIGH]
        
        for priority in priorities_to_test:
            # Arrange
            task = Task(
                title=f"Task {priority.value}",
                description="Test",
                category="Test",
                priority=priority
            )
            
            # Act
            result = self.presenter.to_dict(task)
            
            # Assert
            assert result['priority'] == priority.value

    def test_to_dict_task_different_statuses(self):
        """Test to_dict with different status values"""
        statuses_to_test = [Status.PENDING, Status.IN_PROGRESS, Status.COMPLETED]
        
        for status in statuses_to_test:
            # Arrange
            task = Task(
                title=f"Task {status.value}",
                description="Test",
                category="Test"
            )
            task.change_status(status)
            
            # Act
            result = self.presenter.to_dict(task)
            
            # Assert
            assert result['status'] == status.value

    # ===== FROM_DICT CONVERSION TESTS =====

    def test_from_dict_complete_data(self):
        """Test creating task from complete dictionary data"""
        # Arrange
        data = {
            'id': 'test-id-123',
            'title': 'Dict Task',
            'description': 'From dictionary',
            'category': 'Work',
            'priority': Priority.HIGH.value,
            'status': Status.IN_PROGRESS.value,
            'created_at': '2024-01-15T10:30:45',
            'due_date': '2024-12-31',
            'completed_at': None
        }
        
        # Act
        result = self.presenter.from_dict(data)
        
        # Assert
        assert isinstance(result, Task)
        assert result.id == 'test-id-123'
        assert result.title == 'Dict Task'
        assert result.description == 'From dictionary'
        assert result.category == 'Work'
        assert result.priority == Priority.HIGH
        assert result.status == Status.IN_PROGRESS
        assert result.due_date == date(2024, 12, 31)
        assert result.completed_at is None

    def test_from_dict_minimal_required_fields(self):
        """Test creating task from dictionary with minimal required fields"""
        # Arrange
        data = {
            'id': 'minimal-id',
            'title': 'Minimal Task',
            'description': 'Basic task',
            'category': 'General',
            'priority': Priority.LOW.value,
            'status': Status.PENDING.value,
            'created_at': '2024-01-15T10:30:45'
        }
        
        # Act
        result = self.presenter.from_dict(data)
        
        # Assert
        assert result.title == 'Minimal Task'
        assert result.priority == Priority.LOW
        assert result.status == Status.PENDING
        assert result.due_date is None

    def test_from_dict_with_completed_at(self):
        """Test creating completed task from dictionary"""
        # Arrange
        data = {
            'id': 'completed-id',
            'title': 'Completed Task',
            'description': 'Done task',
            'category': 'Work',
            'priority': Priority.MEDIUM.value,
            'status': Status.COMPLETED.value,
            'created_at': '2024-01-15T10:30:45',
            'completed_at': '2024-01-15T15:45:30'
        }
        
        # Act
        result = self.presenter.from_dict(data)
        
        # Assert
        assert result.status == Status.COMPLETED
        assert result.completed_at is not None
        assert result.completed_at.isoformat() == '2024-01-15T15:45:30'

    def test_from_dict_missing_required_field(self):
        """Test from_dict with missing required field raises error"""
        # Arrange - missing 'title' field
        data = {
            'id': 'test-id',
            'description': 'Missing title',
            'category': 'Test',
            'priority': Priority.MEDIUM.value,
            'status': Status.PENDING.value,
            'created_at': '2024-01-15T10:30:45'
        }
        
        # Act & Assert
        with pytest.raises(TaskValidationError) as exc_info:
            self.presenter.from_dict(data)
        
        assert "Required field missing: title" in str(exc_info.value)

    def test_from_dict_invalid_priority_value(self):
        """Test from_dict with invalid priority value"""
        # Arrange
        data = {
            'id': 'test-id',
            'title': 'Test Task',
            'description': 'Test',
            'category': 'Test',
            'priority': 'INVALID_PRIORITY',
            'status': Status.PENDING.value,
            'created_at': '2024-01-15T10:30:45'
        }
        
        # Act & Assert
        with pytest.raises(TaskValidationError) as exc_info:
            self.presenter.from_dict(data)
        
        assert "Error creating task from dictionary" in str(exc_info.value)

    def test_from_dict_invalid_date_format(self):
        """Test from_dict with invalid date format"""
        # Arrange
        data = {
            'id': 'test-id',
            'title': 'Test Task',
            'description': 'Test',
            'category': 'Test',
            'priority': Priority.MEDIUM.value,
            'status': Status.PENDING.value,
            'created_at': '2024-01-15T10:30:45',
            'due_date': 'INVALID_DATE'
        }
        
        # Act & Assert
        with pytest.raises(TaskValidationError):
            self.presenter.from_dict(data)

    # ===== TXT FORMAT CONVERSION TESTS =====

    @patch('presentation.presenters.task_presenter.datetime')
    def test_to_txt_format_single_task(self, mock_datetime):
        """Test converting single task to txt format"""
        # Arrange
        mock_datetime.now.return_value = self.mock_datetime
        tasks = [self.sample_task]
        
        # Act
        result = self.presenter._to_txt_format(tasks)
        
        # Assert
        assert isinstance(result, str)
        assert "📋 Relatório de Tarefas" in result
        assert "Data: 15/01/2024 10:30" in result
        assert "Total de tarefas: 1" in result
        assert "Test Task" in result
        assert "Test Description" in result

    @patch('presentation.presenters.task_presenter.datetime')
    def test_to_txt_format_multiple_tasks(self, mock_datetime):
        """Test converting multiple tasks to txt format"""
        # Arrange
        mock_datetime.now.return_value = self.mock_datetime
        
        task1 = Task("Task 1", "Desc 1", "Cat 1")
        task2 = Task("Task 2", "Desc 2", "Cat 2", Priority.HIGH)
        tasks = [task1, task2]
        
        # Act
        result = self.presenter._to_txt_format(tasks)
        
        # Assert
        assert "Total de tarefas: 2" in result
        assert "1." in result and "Task 1" in result
        assert "2." in result and "Task 2" in result
        assert "Desc 1" in result
        assert "Desc 2" in result

    @patch('presentation.presenters.task_presenter.datetime')
    def test_to_txt_format_empty_list(self, mock_datetime):
        """Test converting empty task list to txt format"""
        # Arrange
        mock_datetime.now.return_value = self.mock_datetime
        tasks = []
        
        # Act
        result = self.presenter._to_txt_format(tasks)
        
        # Assert
        assert "Total de tarefas: 0" in result
        assert "📋 Relatório de Tarefas" in result

    @patch('presentation.presenters.task_presenter.datetime')
    def test_to_txt_format_task_without_description(self, mock_datetime):
        """Test txt format with task that has no description"""
        # Arrange
        mock_datetime.now.return_value = self.mock_datetime
        task = Task("Title Only", "", "Category")
        tasks = [task]
        
        # Act
        result = self.presenter._to_txt_format(tasks)
        
        # Assert
        assert "Title Only" in result
        # Should not show empty description line
        assert "Descrição:" not in result or "Descrição: \n" not in result

    # ===== EXPORT FORMAT TESTS =====

    @patch('presentation.presenters.task_presenter.datetime')
    def test_to_export_format_json(self, mock_datetime):
        """Test exporting tasks to JSON format"""
        # Arrange
        mock_datetime.now.return_value = self.mock_datetime
        tasks = [self.sample_task]
        
        # Act
        result = self.presenter.to_export_format(tasks, 'json')
        
        # Assert
        assert isinstance(result, dict)
        assert 'exportacao' in result
        assert 'tasks' in result
        assert result['exportacao']['total_tarefas'] == 1
        assert len(result['tasks']) == 1
        assert result['tasks'][0]['title'] == "Test Task"

    @patch('presentation.presenters.task_presenter.datetime')
    def test_to_export_format_json_multiple_tasks(self, mock_datetime):
        """Test exporting multiple tasks to JSON format"""
        # Arrange
        mock_datetime.now.return_value = self.mock_datetime
        
        task1 = Task("Task 1", "Desc 1", "Cat 1")
        task2 = Task("Task 2", "Desc 2", "Cat 2")
        tasks = [task1, task2]
        
        # Act
        result = self.presenter.to_export_format(tasks, 'json')
        
        # Assert
        assert result['exportacao']['total_tarefas'] == 2
        assert len(result['tasks']) == 2

    def test_to_export_format_other_format_delegates_to_parent(self):
        """Test that non-JSON formats delegate to parent class"""
        # Arrange
        tasks = [self.sample_task]
        
        # Act
        result = self.presenter.to_export_format(tasks, 'txt')
        
        # Assert - Should call parent implementation
        assert isinstance(result, str)  # txt format returns string
        assert "📋 Relatório de Tarefas" in result

    # ===== EDGE CASES AND ERROR HANDLING TESTS =====

    def test_from_dict_none_data(self):
        """Test from_dict with None data"""
        # Act & Assert
        with pytest.raises(TaskValidationError):
            self.presenter.from_dict(None)

    def test_from_dict_empty_dict(self):
        """Test from_dict with empty dictionary"""
        # Act & Assert
        with pytest.raises(TaskValidationError) as exc_info:
            self.presenter.from_dict({})
        
        assert "Required field missing" in str(exc_info.value)

    def test_to_dict_preserves_task_state(self):
        """Test that to_dict doesn't modify the original task"""
        # Arrange
        original_title = self.sample_task.title
        original_status = self.sample_task.status
        
        # Act
        result = self.presenter.to_dict(self.sample_task)
        
        # Assert - Original task unchanged
        assert self.sample_task.title == original_title
        assert self.sample_task.status == original_status

    def test_round_trip_conversion(self):
        """Test task -> dict -> task conversion preserves data"""
        # Arrange
        original_task = Task(
            title="Round Trip Task",
            description="Test round trip",
            category="Testing",
            priority=Priority.HIGH,
            due_date=date(2024, 6, 15)
        )
        original_task.change_status(Status.IN_PROGRESS)
        
        # Act
        task_dict = self.presenter.to_dict(original_task)
        reconstructed_task = self.presenter.from_dict(task_dict)
        
        # Assert - Key fields preserved
        assert reconstructed_task.title == original_task.title
        assert reconstructed_task.description == original_task.description
        assert reconstructed_task.category == original_task.category
        assert reconstructed_task.priority == original_task.priority
        assert reconstructed_task.status == original_task.status
        assert reconstructed_task.due_date == original_task.due_date

    def test_export_format_case_insensitive(self):
        """Test export format parameter is case insensitive"""
        # Arrange
        tasks = [self.sample_task]
        
        # Act & Assert - Different case variations
        result_lower = self.presenter.to_export_format(tasks, 'json')
        result_upper = self.presenter.to_export_format(tasks, 'JSON')
        result_mixed = self.presenter.to_export_format(tasks, 'Json')
        
        # All should produce JSON format
        for result in [result_lower, result_upper, result_mixed]:
            assert isinstance(result, dict)
            assert 'exportacao' in result
            assert 'tasks' in result