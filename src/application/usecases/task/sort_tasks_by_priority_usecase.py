from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.task.dto.input.search_input_dtos import SortTasksByPriorityInputDTO
from application.usecases.task.dto.output.search_output_dtos import SortTasksOutputDTO

class SortTasksByPriorityUseCase(BaseUseCase):
    """Use case for sorting tasks by priority."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: SortTasksByPriorityInputDTO) -> SortTasksOutputDTO:
        """
        Sort tasks by priority.
        
        Args:
            input_dto: SortTasksByPriorityInputDTO with sorting parameters
            
        Returns:
            SortTasksByPriorityOutputDTO with sorted tasks
        """
        try:
            if not isinstance(input_dto.reverse, bool):
                raise ValueError("reverse must be a boolean")
            
            tasks = self._task_repository.get_all()
            # Priority enum values: LOW=1, MEDIUM=2, HIGH=3, URGENT=4
            sorted_tasks = sorted(tasks, key=lambda task: task.priority.value, reverse=input_dto.reverse)
            
            return SortTasksOutputDTO(
                tasks=sorted_tasks,
                success=True,
                message=f"Tasks sorted by priority ({'high to low' if input_dto.reverse else 'low to high'})",
                sort_criteria=f"priority ({'desc' if input_dto.reverse else 'asc'})"
            )
            
        except Exception as e:
            return SortTasksOutputDTO(
                tasks=[],
                success=False,
                message=f"Error sorting tasks by priority: {str(e)}",
                sort_criteria=f"priority ({'desc' if input_dto.reverse else 'asc'})"
            )