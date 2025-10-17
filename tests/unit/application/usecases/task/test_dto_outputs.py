"""Tests for output DTOs"""
import pytest
from datetime import datetime
from src.domain.entities.task import Task
from src.domain.enums.priority import Priority

from src.application.usecases.task.dto.output.task_output_dtos import (
    CreateTaskOutputDTO,
    UpdateTaskOutputDTO,
    DeleteTaskOutputDTO,
    ListTasksOutputDTO,
    GetTaskOutputDTO,
    MarkTaskCompletedOutputDTO,
    ClearCompletedTasksOutputDTO,
    ExportTasksOutputDTO,
    CreateBackupOutputDTO
)

from src.application.usecases.task.dto.output.search_output_dtos import (
    SearchTasksOutputDTO
)

from src.application.usecases.task.dto.output.statistics_output_dtos import (
    StatisticsOutputDTO,
    PriorityAnalysisOutputDTO,
    TaskStatusReportOutputDTO
)


class TestTaskOutputDTOs:
    """Tests for task output DTOs"""
    
    def test_create_task_output_dto(self):
        """Test CreateTaskOutputDTO"""
        dto = CreateTaskOutputDTO(
            success=True,
            message="Task created",
            task_id="123"
        )
        
        assert dto.success is True
        assert dto.message == "Task created"
        assert dto.task_id == "123"
        assert isinstance(dto.timestamp, datetime)
    
    def test_update_task_output_dto_with_task(self):
        """Test UpdateTaskOutputDTO with task"""
        task = Task(title="Test Task")
        dto = UpdateTaskOutputDTO(
            success=True,
            message="Task updated",
            task=task
        )
        
        assert dto.success is True
        assert dto.task == task
        assert isinstance(dto.timestamp, datetime)
    
    def test_delete_task_output_dto(self):
        """Test DeleteTaskOutputDTO"""
        dto = DeleteTaskOutputDTO(
            success=True,
            message="Task deleted",
            deleted_task_id="456"
        )
        
        assert dto.success is True
        assert dto.deleted_task_id == "456"
        assert isinstance(dto.timestamp, datetime)
    
    def test_list_tasks_output_dto_with_tasks(self):
        """Test ListTasksOutputDTO with tasks"""
        tasks = [
            Task(title="Task 1"),
            Task(title="Task 2")
        ]
        
        dto = ListTasksOutputDTO(
            success=True,
            message="Tasks listed",
            tasks=tasks
        )
        
        assert dto.success is True
        assert len(dto.tasks) == 2
        assert dto.total_count == 2  # Should be set automatically
        assert isinstance(dto.timestamp, datetime)
    
    def test_list_tasks_output_dto_without_tasks(self):
        """Test ListTasksOutputDTO without tasks (None)"""
        dto = ListTasksOutputDTO(
            success=True,
            message="No tasks",
            tasks=None
        )
        
        assert dto.success is True
        assert dto.tasks == []  # Should be initialized to empty list
        assert dto.total_count == 0
    
    def test_export_tasks_output_dto(self):
        """Test ExportTasksOutputDTO"""
        dto = ExportTasksOutputDTO(
            success=True,
            message="Tasks exported",
            filepath="/path/to/file.csv",
            tasks_count=10
        )
        
        assert dto.success is True
        assert dto.filepath == "/path/to/file.csv"
        assert dto.tasks_count == 10
        assert isinstance(dto.timestamp, datetime)


class TestSearchOutputDTOs:
    """Tests for search output DTOs"""
    
    def test_search_tasks_output_dto(self):
        """Test SearchTasksOutputDTO"""
        tasks = [Task(title="Found Task")]
        
        dto = SearchTasksOutputDTO(
            success=True,
            message="Tasks found",
            tasks=tasks,
            search_criteria="title contains 'test'"
        )
        
        assert dto.success is True
        assert len(dto.tasks) == 1
        assert dto.total_found == 1
        assert dto.search_criteria == "title contains 'test'"
        assert isinstance(dto.timestamp, datetime)
    
    def test_search_tasks_output_dto_empty(self):
        """Test SearchTasksOutputDTO with no tasks"""
        dto = SearchTasksOutputDTO(
            success=True,
            message="No tasks found",
            tasks=[],
            search_criteria="category = 'nonexistent'"
        )
        
        assert dto.success is True
        assert len(dto.tasks) == 0
        assert dto.total_found == 0


class TestStatisticsOutputDTOs:
    """Tests for statistics output DTOs"""
    
    def test_statistics_output_dto(self):
        """Test StatisticsOutputDTO"""
        dto = StatisticsOutputDTO(
            success=True,
            message="Statistics generated",
            total_tasks=100,
            status_count={"pending": 50, "completed": 50},
            priority_count={"high": 10, "medium": 60, "low": 30},
            category_count={"work": 70, "personal": 30},
            completion_rate=50.0,
            overdue_count=5
        )
        
        assert dto.success is True
        assert dto.total_tasks == 100
        assert dto.status_count["pending"] == 50
        assert dto.completion_rate == 50.0
        assert dto.overdue_count == 5
        assert isinstance(dto.timestamp, datetime)
    
    def test_priority_analysis_output_dto(self):
        """Test PriorityAnalysisOutputDTO"""
        analysis_data = {
            "high_priority_count": 10,
            "medium_priority_count": 20,
            "low_priority_count": 15,
            "high_priority_percentage": 22.2,
            "recommendations": ["Focus on high priority tasks"]
        }
        dto = PriorityAnalysisOutputDTO(
            success=True,
            message="Priority analysis complete",
            analysis_data=analysis_data
        )
        
        assert dto.success is True
        assert dto.analysis_data["high_priority_count"] == 10
        assert dto.analysis_data["medium_priority_count"] == 20
        assert dto.analysis_data["low_priority_count"] == 15
        assert dto.analysis_data["high_priority_percentage"] == 22.2
        assert len(dto.analysis_data["recommendations"]) == 1
        assert isinstance(dto.timestamp, datetime)
    
    def test_task_status_report_output_dto(self):
        """Test TaskStatusReportOutputDTO"""
        report_data = {
            "pending_tasks": 25,
            "completed_tasks": 75,
            "overdue_tasks": 3,
            "completion_percentage": 75.0,
            "overdue_percentage": 3.0,
            "report_summary": "Most tasks are completed"
        }
        dto = TaskStatusReportOutputDTO(
            success=True,
            message="Status report generated",
            report_data=report_data
        )
        
        assert dto.success is True
        assert dto.report_data["pending_tasks"] == 25
        assert dto.report_data["completed_tasks"] == 75
        assert dto.report_data["completion_percentage"] == 75.0
        assert dto.report_data["report_summary"] == "Most tasks are completed"
        assert isinstance(dto.timestamp, datetime)