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
    """Container for Use Cases with dependency injection"""
    
    def __init__(self, database_url: str = "sqlite:///tasks.db"):
        # Initialize repository
        self.task_repository = TaskRepository(get_session)
        
        # Initialize Use Cases with repository dependency
        self._create_task_usecase = None
        self._list_tasks_usecase = None
        self._get_task_by_id_usecase = None
        self._get_task_count_usecase = None
        self._get_all_categories_usecase = None
        self._clear_completed_tasks_usecase = None
        self._search_tasks_by_title_usecase = None
        self._filter_tasks_by_status_usecase = None
        self._filter_tasks_by_priority_usecase = None
        self._filter_tasks_by_category_usecase = None
        self._get_overdue_tasks_usecase = None
        self._update_task_usecase = None
        self._delete_task_usecase = None
        self._mark_task_completed_usecase = None
        self._generate_statistics_usecase = None
        
        # Corrected Use Cases
        self._search_tasks_multiple_criteria_usecase = None
        self._sort_tasks_by_date_usecase = None
        self._sort_tasks_by_priority_usecase = None
        self._sort_tasks_by_title_usecase = None
        self._export_tasks_to_json_usecase = None
        self._export_tasks_to_csv_usecase = None
        self._generate_task_status_report_usecase = None
    
    # Core task operations
    def get_create_task_usecase(self) -> CreateTaskUseCase:
        if self._create_task_usecase is None:
            self._create_task_usecase = CreateTaskUseCase(self.task_repository)
        return self._create_task_usecase
    
    def get_list_tasks_usecase(self) -> ListTasksUseCase:
        if self._list_tasks_usecase is None:
            self._list_tasks_usecase = ListTasksUseCase(self.task_repository)
        return self._list_tasks_usecase
    
    def get_get_task_by_id_usecase(self) -> GetTaskByIdUseCase:
        if self._get_task_by_id_usecase is None:
            self._get_task_by_id_usecase = GetTaskByIdUseCase(self.task_repository)
        return self._get_task_by_id_usecase
    
    def get_get_task_count_usecase(self) -> GetTaskCountUseCase:
        if self._get_task_count_usecase is None:
            self._get_task_count_usecase = GetTaskCountUseCase(self.task_repository)
        return self._get_task_count_usecase
    
    def get_get_all_categories_usecase(self) -> GetAllCategoriesUseCase:
        if self._get_all_categories_usecase is None:
            self._get_all_categories_usecase = GetAllCategoriesUseCase(self.task_repository)
        return self._get_all_categories_usecase
    
    def get_clear_completed_tasks_usecase(self) -> ClearCompletedTasksUseCase:
        if self._clear_completed_tasks_usecase is None:
            self._clear_completed_tasks_usecase = ClearCompletedTasksUseCase(self.task_repository)
        return self._clear_completed_tasks_usecase
    
    # Search operations
    def get_search_tasks_by_title_usecase(self) -> SearchTasksByTitleUseCase:
        if self._search_tasks_by_title_usecase is None:
            self._search_tasks_by_title_usecase = SearchTasksByTitleUseCase(self.task_repository)
        return self._search_tasks_by_title_usecase
    
    # Filter operations
    def get_filter_tasks_by_status_usecase(self) -> FilterTasksByStatusUseCase:
        if self._filter_tasks_by_status_usecase is None:
            self._filter_tasks_by_status_usecase = FilterTasksByStatusUseCase(self.task_repository)
        return self._filter_tasks_by_status_usecase
    
    def get_filter_tasks_by_priority_usecase(self) -> FilterTasksByPriorityUseCase:
        if self._filter_tasks_by_priority_usecase is None:
            self._filter_tasks_by_priority_usecase = FilterTasksByPriorityUseCase(self.task_repository)
        return self._filter_tasks_by_priority_usecase
    
    def get_filter_tasks_by_category_usecase(self) -> FilterTasksByCategoryUseCase:
        if self._filter_tasks_by_category_usecase is None:
            self._filter_tasks_by_category_usecase = FilterTasksByCategoryUseCase(self.task_repository)
        return self._filter_tasks_by_category_usecase
    
    def get_get_overdue_tasks_usecase(self) -> GetOverdueTasksUseCase:
        if self._get_overdue_tasks_usecase is None:
            self._get_overdue_tasks_usecase = GetOverdueTasksUseCase(self.task_repository)
        return self._get_overdue_tasks_usecase
    
    # Task modification operations
    def get_update_task_usecase(self) -> UpdateTaskUseCase:
        if self._update_task_usecase is None:
            self._update_task_usecase = UpdateTaskUseCase(self.task_repository)
        return self._update_task_usecase
    
    def get_delete_task_usecase(self) -> DeleteTaskUseCase:
        if self._delete_task_usecase is None:
            self._delete_task_usecase = DeleteTaskUseCase(self.task_repository)
        return self._delete_task_usecase
    
    def get_mark_task_completed_usecase(self) -> MarkTaskCompletedUseCase:
        if self._mark_task_completed_usecase is None:
            self._mark_task_completed_usecase = MarkTaskCompletedUseCase(self.task_repository)
        return self._mark_task_completed_usecase
    
    # Statistics operations
    def get_generate_statistics_usecase(self) -> GenerateStatisticsUseCase:
        if self._generate_statistics_usecase is None:
            self._generate_statistics_usecase = GenerateStatisticsUseCase(self.task_repository)
        return self._generate_statistics_usecase
    
    # Corrected Use Cases
    def get_search_tasks_multiple_criteria_usecase(self) -> SearchTasksMultipleCriteriaUseCase:
        if self._search_tasks_multiple_criteria_usecase is None:
            self._search_tasks_multiple_criteria_usecase = SearchTasksMultipleCriteriaUseCase(self.task_repository)
        return self._search_tasks_multiple_criteria_usecase
    
    def get_sort_tasks_by_date_usecase(self) -> SortTasksByDateUseCase:
        if self._sort_tasks_by_date_usecase is None:
            self._sort_tasks_by_date_usecase = SortTasksByDateUseCase(self.task_repository)
        return self._sort_tasks_by_date_usecase
    
    def get_sort_tasks_by_priority_usecase(self) -> SortTasksByPriorityUseCase:
        if self._sort_tasks_by_priority_usecase is None:
            self._sort_tasks_by_priority_usecase = SortTasksByPriorityUseCase(self.task_repository)
        return self._sort_tasks_by_priority_usecase
    
    def get_sort_tasks_by_title_usecase(self) -> SortTasksByTitleUseCase:
        if self._sort_tasks_by_title_usecase is None:
            self._sort_tasks_by_title_usecase = SortTasksByTitleUseCase(self.task_repository)
        return self._sort_tasks_by_title_usecase
    
    def get_export_tasks_to_json_usecase(self) -> ExportTasksToJsonUseCase:
        if self._export_tasks_to_json_usecase is None:
            self._export_tasks_to_json_usecase = ExportTasksToJsonUseCase(self.task_repository)
        return self._export_tasks_to_json_usecase
    
    def get_export_tasks_to_csv_usecase(self) -> ExportTasksToCsvUseCase:
        if self._export_tasks_to_csv_usecase is None:
            self._export_tasks_to_csv_usecase = ExportTasksToCsvUseCase(self.task_repository)
        return self._export_tasks_to_csv_usecase
    
    def get_generate_task_status_report_usecase(self) -> GenerateTaskStatusReportUseCase:
        if self._generate_task_status_report_usecase is None:
            self._generate_task_status_report_usecase = GenerateTaskStatusReportUseCase(self.task_repository)
        return self._generate_task_status_report_usecase