from .task_input_dtos import (
    CreateTaskInputDTO,
    UpdateTaskInputDTO,
    DeleteTaskInputDTO,
    GetTaskInputDTO,
    MarkTaskCompletedInputDTO,
    ListTasksInputDTO,
    ClearCompletedTasksInputDTO
)

from .search_input_dtos import (
    SearchTasksByTitleInputDTO,
    FilterTasksByStatusInputDTO,
    FilterTasksByPriorityInputDTO,
    FilterTasksByCategoryInputDTO,
    GetOverdueTasksInputDTO,
    SortTasksInputDTO,
    GetCategoriesInputDTO,
    SearchByMultipleCriteriaInputDTO,
    SortTasksByDateInputDTO,
    SortTasksByPriorityInputDTO,
    SortTasksByTitleInputDTO,
    ExportTasksToJsonInputDTO,
    ExportTasksToCsvInputDTO,
    CreateBackupInputDTO,
    GetAllCategoriesInputDTO,
    GetTaskCountInputDTO,
    SearchTasksMultipleCriteriaInputDTO
)

from .statistics_input_dtos import (
    GenerateStatisticsInputDTO,
    GetCompletionRateInputDTO,
    GetOverdueRateInputDTO,
    GetPriorityDistributionInputDTO,
    GenerateTaskStatusReportInputDTO,
    GeneratePriorityAnalysisInputDTO
)

__all__ = [
    # Task operations
    'CreateTaskInputDTO',
    'UpdateTaskInputDTO',
    'DeleteTaskInputDTO',
    'GetTaskInputDTO',
    'MarkTaskCompletedInputDTO',
    'ListTasksInputDTO',
    'ClearCompletedTasksInputDTO',
    'GetTaskCountInputDTO',
    
    # Search operations
    'SearchTasksByTitleInputDTO',
    'FilterTasksByStatusInputDTO',
    'FilterTasksByPriorityInputDTO',
    'FilterTasksByCategoryInputDTO',
    'GetOverdueTasksInputDTO',
    'SortTasksInputDTO',
    'GetCategoriesInputDTO',
    'SearchByMultipleCriteriaInputDTO',
    'SortTasksByDateInputDTO',
    'SortTasksByPriorityInputDTO',
    'SortTasksByTitleInputDTO',
    'ExportTasksToJsonInputDTO',
    'ExportTasksToCsvInputDTO',
    'CreateBackupInputDTO',
    'GetAllCategoriesInputDTO',
    'SearchTasksMultipleCriteriaInputDTO',
    
    # Statistics operations
    'GenerateStatisticsInputDTO',
    'GetCompletionRateInputDTO',
    'GetOverdueRateInputDTO',
    'GetPriorityDistributionInputDTO',
    'GenerateTaskStatusReportInputDTO',
    'GeneratePriorityAnalysisInputDTO'
]