"""Use Case Container using Punq for dependency injection"""

import punq
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from infrastructure.repositories.task_repository import TaskRepository  
from infrastructure.database import get_session

# Import all use cases
from application.usecases.task.create_task_usecase import CreateTaskUseCase
from application.usecases.task.list_tasks_usecase import ListTasksUseCase
from application.usecases.task.get_task_by_id_usecase import GetTaskByIdUseCase
from application.usecases.task.get_task_count_usecase import GetTaskCountUseCase
from application.usecases.task.get_all_categories_usecase import GetAllCategoriesUseCase
from application.usecases.task.clear_completed_tasks_usecase import ClearCompletedTasksUseCase
from application.usecases.task.search_tasks_by_title_usecase import SearchTasksByTitleUseCase
from application.usecases.task.filter_tasks_by_status_usecase import FilterTasksByStatusUseCase
from application.usecases.task.filter_tasks_by_priority_usecase import FilterTasksByPriorityUseCase
from application.usecases.task.filter_tasks_by_category_usecase import FilterTasksByCategoryUseCase
from application.usecases.task.get_overdue_tasks_usecase import GetOverdueTasksUseCase
from application.usecases.task.update_task_usecase import UpdateTaskUseCase
from application.usecases.task.delete_task_usecase import DeleteTaskUseCase
from application.usecases.task.mark_task_completed_usecase import MarkTaskCompletedUseCase
from application.usecases.task.generate_statistics_usecase import GenerateStatisticsUseCase

# Use Cases corrigidos (imports absolutos)
from application.usecases.task.search_tasks_multiple_criteria_usecase import SearchTasksMultipleCriteriaUseCase
from application.usecases.task.sort_tasks_by_date_usecase import SortTasksByDateUseCase
from application.usecases.task.sort_tasks_by_priority_usecase import SortTasksByPriorityUseCase
from application.usecases.task.sort_tasks_by_title_usecase import SortTasksByTitleUseCase
from application.usecases.task.export_tasks_to_json_usecase import ExportTasksToJsonUseCase
from application.usecases.task.export_tasks_to_csv_usecase import ExportTasksToCsvUseCase
from application.usecases.task.generate_task_status_report_usecase import GenerateTaskStatusReportUseCase


class UseCaseContainer:
    """Container for Use Cases with Punq dependency injection"""
    
    def __init__(self, database_url: str = "sqlite:///tasks.db"):
        self.database_url = database_url
        self.container = punq.Container()
        self._configure_dependencies()
    
    def _configure_dependencies(self) -> None:
        """Configure all application dependencies and use cases"""
        
        # Register repository with session factory
        self.container.register(TaskRepository, instance=TaskRepository(get_session))
        self.container.register(TaskRepositoryInterface, instance=self.container.resolve(TaskRepository))
        
        # Register all use cases - punq resolves TaskRepositoryInterface automatically
        # Core task operations
        self.container.register(CreateTaskUseCase)
        self.container.register(ListTasksUseCase)
        self.container.register(GetTaskByIdUseCase)
        self.container.register(GetTaskCountUseCase)
        self.container.register(GetAllCategoriesUseCase)
        self.container.register(ClearCompletedTasksUseCase)
        
        # Search and filter operations
        self.container.register(SearchTasksByTitleUseCase)
        self.container.register(SearchTasksMultipleCriteriaUseCase)
        self.container.register(FilterTasksByStatusUseCase)
        self.container.register(FilterTasksByPriorityUseCase)
        self.container.register(FilterTasksByCategoryUseCase)
        self.container.register(GetOverdueTasksUseCase)
        
        # Task modification operations
        self.container.register(UpdateTaskUseCase)
        self.container.register(DeleteTaskUseCase)
        self.container.register(MarkTaskCompletedUseCase)
        
        # Statistics operations
        self.container.register(GenerateStatisticsUseCase)
        
        # Corrected Use Cases
        self.container.register(SortTasksByDateUseCase)
        self.container.register(SortTasksByPriorityUseCase)
        self.container.register(SortTasksByTitleUseCase)
        self.container.register(ExportTasksToJsonUseCase)
        self.container.register(ExportTasksToCsvUseCase)
        self.container.register(GenerateTaskStatusReportUseCase)
    
    # Core task operations - mantendo mesma interface do container antigo
    def get_create_task_usecase(self) -> CreateTaskUseCase:
        return self.container.resolve(CreateTaskUseCase)
    
    def get_list_tasks_usecase(self) -> ListTasksUseCase:
        return self.container.resolve(ListTasksUseCase)
    
    def get_get_task_by_id_usecase(self) -> GetTaskByIdUseCase:
        return self.container.resolve(GetTaskByIdUseCase)
    
    def get_get_task_count_usecase(self) -> GetTaskCountUseCase:
        return self.container.resolve(GetTaskCountUseCase)
    
    def get_get_all_categories_usecase(self) -> GetAllCategoriesUseCase:
        return self.container.resolve(GetAllCategoriesUseCase)
    
    def get_clear_completed_tasks_usecase(self) -> ClearCompletedTasksUseCase:
        return self.container.resolve(ClearCompletedTasksUseCase)
    
    # Search operations
    def get_search_tasks_by_title_usecase(self) -> SearchTasksByTitleUseCase:
        return self.container.resolve(SearchTasksByTitleUseCase)
    
    # Filter operations
    def get_filter_tasks_by_status_usecase(self) -> FilterTasksByStatusUseCase:
        return self.container.resolve(FilterTasksByStatusUseCase)
    
    def get_filter_tasks_by_priority_usecase(self) -> FilterTasksByPriorityUseCase:
        return self.container.resolve(FilterTasksByPriorityUseCase)
    
    def get_filter_tasks_by_category_usecase(self) -> FilterTasksByCategoryUseCase:
        return self.container.resolve(FilterTasksByCategoryUseCase)
    
    def get_get_overdue_tasks_usecase(self) -> GetOverdueTasksUseCase:
        return self.container.resolve(GetOverdueTasksUseCase)
    
    # Task modification operations
    def get_update_task_usecase(self) -> UpdateTaskUseCase:
        return self.container.resolve(UpdateTaskUseCase)
    
    def get_delete_task_usecase(self) -> DeleteTaskUseCase:
        return self.container.resolve(DeleteTaskUseCase)
    
    def get_mark_task_completed_usecase(self) -> MarkTaskCompletedUseCase:
        return self.container.resolve(MarkTaskCompletedUseCase)
    
    # Statistics operations
    def get_generate_statistics_usecase(self) -> GenerateStatisticsUseCase:
        return self.container.resolve(GenerateStatisticsUseCase)
    
    # Corrected Use Cases
    def get_search_tasks_multiple_criteria_usecase(self) -> SearchTasksMultipleCriteriaUseCase:
        return self.container.resolve(SearchTasksMultipleCriteriaUseCase)
    
    def get_sort_tasks_by_date_usecase(self) -> SortTasksByDateUseCase:
        return self.container.resolve(SortTasksByDateUseCase)
    
    def get_sort_tasks_by_priority_usecase(self) -> SortTasksByPriorityUseCase:
        return self.container.resolve(SortTasksByPriorityUseCase)
    
    def get_sort_tasks_by_title_usecase(self) -> SortTasksByTitleUseCase:
        return self.container.resolve(SortTasksByTitleUseCase)
    
    def get_export_tasks_to_json_usecase(self) -> ExportTasksToJsonUseCase:
        return self.container.resolve(ExportTasksToJsonUseCase)
    
    def get_export_tasks_to_csv_usecase(self) -> ExportTasksToCsvUseCase:
        return self.container.resolve(ExportTasksToCsvUseCase)
    
    def get_generate_task_status_report_usecase(self) -> GenerateTaskStatusReportUseCase:
        return self.container.resolve(GenerateTaskStatusReportUseCase)
    
    # Infrastructure services
    def get_repository(self) -> TaskRepositoryInterface:
        return self.container.resolve(TaskRepositoryInterface)


# Factory function for easy container creation
def create_use_case_container(database_url: str = "sqlite:///tasks.db") -> UseCaseContainer:
    """Create and configure the application use case container"""
    return UseCaseContainer(database_url)