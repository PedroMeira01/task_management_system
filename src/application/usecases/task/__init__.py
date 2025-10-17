# Imports funcionais (sem problemas de import relativo)
from .create_task_usecase import CreateTaskUseCase
from .update_task_usecase import UpdateTaskUseCase
from .delete_task_usecase import DeleteTaskUseCase
from .list_tasks_usecase import ListTasksUseCase
from .get_task_by_id_usecase import GetTaskByIdUseCase
from .get_task_count_usecase import GetTaskCountUseCase
from .mark_task_completed_usecase import MarkTaskCompletedUseCase
from .clear_completed_tasks_usecase import ClearCompletedTasksUseCase
from .search_tasks_by_title_usecase import SearchTasksByTitleUseCase
from .filter_tasks_by_status_usecase import FilterTasksByStatusUseCase
from .filter_tasks_by_priority_usecase import FilterTasksByPriorityUseCase
from .filter_tasks_by_category_usecase import FilterTasksByCategoryUseCase
from .get_overdue_tasks_usecase import GetOverdueTasksUseCase
from .get_all_categories_usecase import GetAllCategoriesUseCase
from .create_backup_usecase import CreateBackupUseCase
from .generate_statistics_usecase import GenerateStatisticsUseCase

# Imports corrigidos (após correção de imports relativos)
from .search_tasks_multiple_criteria_usecase import SearchTasksMultipleCriteriaUseCase
from .sort_tasks_by_date_usecase import SortTasksByDateUseCase
from .sort_tasks_by_priority_usecase import SortTasksByPriorityUseCase
from .sort_tasks_by_title_usecase import SortTasksByTitleUseCase
from .export_tasks_to_json_usecase import ExportTasksToJsonUseCase
from .export_tasks_to_csv_usecase import ExportTasksToCsvUseCase
from .generate_task_status_report_usecase import GenerateTaskStatusReportUseCase
from .generate_priority_analysis_usecase import GeneratePriorityAnalysisUseCase

__all__ = [
    # Core task operations
    'CreateTaskUseCase',
    'UpdateTaskUseCase',
    'DeleteTaskUseCase',
    'ListTasksUseCase',
    'GetTaskByIdUseCase',
    'GetTaskCountUseCase',
    'MarkTaskCompletedUseCase',
    'ClearCompletedTasksUseCase',
    
    # Search and filter operations
    'SearchTasksByTitleUseCase',
    'SearchTasksMultipleCriteriaUseCase',
    'FilterTasksByStatusUseCase',
    'FilterTasksByPriorityUseCase', 
    'FilterTasksByCategoryUseCase',
    'GetOverdueTasksUseCase',
    'GetAllCategoriesUseCase',
    
    # Sorting operations
    'SortTasksByDateUseCase',
    'SortTasksByPriorityUseCase',
    'SortTasksByTitleUseCase',
    
    # Export and backup operations
    'ExportTasksToJsonUseCase',
    'ExportTasksToCsvUseCase',
    'CreateBackupUseCase',
    
    # Statistics and reporting operations
    'GenerateStatisticsUseCase',
    'GenerateTaskStatusReportUseCase',
    'GeneratePriorityAnalysisUseCase'
]