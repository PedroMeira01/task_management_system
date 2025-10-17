"""FastAPI Dependencies - Pure FastAPI Dependency Injection"""

from typing import Generator
from sqlalchemy.orm import Session

try:
    from fastapi import Depends
except ImportError:
    Depends = None

from infrastructure.database import get_session
from infrastructure.repositories.task_repository import TaskRepository

# Use Cases
from application.usecases.task.create_task_usecase import CreateTaskUseCase
from application.usecases.task.list_tasks_usecase import ListTasksUseCase
from application.usecases.task.get_task_by_id_usecase import GetTaskByIdUseCase
from application.usecases.task.update_task_usecase import UpdateTaskUseCase
from application.usecases.task.delete_task_usecase import DeleteTaskUseCase
from application.usecases.task.mark_task_completed_usecase import MarkTaskCompletedUseCase
from application.usecases.task.clear_completed_tasks_usecase import ClearCompletedTasksUseCase
from application.usecases.task.get_all_categories_usecase import GetAllCategoriesUseCase
from application.usecases.task.filter_tasks_by_status_usecase import FilterTasksByStatusUseCase
from application.usecases.task.filter_tasks_by_priority_usecase import FilterTasksByPriorityUseCase
from application.usecases.task.filter_tasks_by_category_usecase import FilterTasksByCategoryUseCase
from application.usecases.task.search_tasks_by_title_usecase import SearchTasksByTitleUseCase
from application.usecases.task.get_overdue_tasks_usecase import GetOverdueTasksUseCase
from application.usecases.task.export_tasks_to_json_usecase import ExportTasksToJsonUseCase
from application.usecases.task.export_tasks_to_csv_usecase import ExportTasksToCsvUseCase
from application.usecases.task.create_backup_usecase import CreateBackupUseCase
from application.usecases.task.generate_statistics_usecase import GenerateStatisticsUseCase
from application.usecases.task.generate_task_status_report_usecase import GenerateTaskStatusReportUseCase
from application.usecases.task.generate_priority_analysis_usecase import GeneratePriorityAnalysisUseCase


# === Base Dependencies ===

def get_db_session() -> Generator[Session, None, None]:
    """Database session dependency"""
    session = get_session()
    try:
        yield session
    finally:
        session.close()


def get_task_repository() -> TaskRepository:
    """Task repository dependency"""
    return TaskRepository()


# === Task Use Case Dependencies ===

def get_create_task_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> CreateTaskUseCase:
    """Create task use case dependency"""
    return CreateTaskUseCase(repository)


def get_list_tasks_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> ListTasksUseCase:
    """List tasks use case dependency"""
    return ListTasksUseCase(repository)


def get_get_task_by_id_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> GetTaskByIdUseCase:
    """Get task by ID use case dependency"""
    return GetTaskByIdUseCase(repository)


def get_update_task_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> UpdateTaskUseCase:
    """Update task use case dependency"""
    return UpdateTaskUseCase(repository)


def get_delete_task_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> DeleteTaskUseCase:
    """Delete task use case dependency"""
    return DeleteTaskUseCase(repository)


def get_mark_task_completed_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> MarkTaskCompletedUseCase:
    """Mark task completed use case dependency"""
    return MarkTaskCompletedUseCase(repository)


def get_clear_completed_tasks_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> ClearCompletedTasksUseCase:
    """Clear completed tasks use case dependency"""
    return ClearCompletedTasksUseCase(repository)


def get_get_all_categories_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> GetAllCategoriesUseCase:
    """Get all categories use case dependency"""
    return GetAllCategoriesUseCase(repository)


def get_filter_tasks_by_status_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> FilterTasksByStatusUseCase:
    """Filter tasks by status use case dependency"""
    return FilterTasksByStatusUseCase(repository)


def get_filter_tasks_by_priority_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> FilterTasksByPriorityUseCase:
    """Filter tasks by priority use case dependency"""
    return FilterTasksByPriorityUseCase(repository)


def get_filter_tasks_by_category_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> FilterTasksByCategoryUseCase:
    """Filter tasks by category use case dependency"""
    return FilterTasksByCategoryUseCase(repository)


def get_search_tasks_by_title_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> SearchTasksByTitleUseCase:
    """Search tasks by title use case dependency"""
    return SearchTasksByTitleUseCase(repository)


def get_get_overdue_tasks_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> GetOverdueTasksUseCase:
    """Get overdue tasks use case dependency"""
    return GetOverdueTasksUseCase(repository)


def get_export_tasks_to_json_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> ExportTasksToJsonUseCase:
    """Export tasks to JSON use case dependency"""
    return ExportTasksToJsonUseCase(repository)


def get_export_tasks_to_csv_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> ExportTasksToCsvUseCase:
    """Export tasks to CSV use case dependency"""
    return ExportTasksToCsvUseCase(repository)


def get_create_backup_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> CreateBackupUseCase:
    """Create backup use case dependency"""
    return CreateBackupUseCase(repository)


# === Statistics Use Case Dependencies ===

def get_generate_statistics_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> GenerateStatisticsUseCase:
    """Generate statistics use case dependency"""
    return GenerateStatisticsUseCase(repository)


def get_generate_task_status_report_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> GenerateTaskStatusReportUseCase:
    """Generate task status report use case dependency"""
    return GenerateTaskStatusReportUseCase(repository)


def get_generate_priority_analysis_use_case(
    repository: TaskRepository = Depends(get_task_repository)
) -> GeneratePriorityAnalysisUseCase:
    """Generate priority analysis use case dependency"""
    return GeneratePriorityAnalysisUseCase(repository)