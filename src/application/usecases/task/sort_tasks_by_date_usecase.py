from datetime import datetime
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.task.dto.input.search_input_dtos import SortTasksByDateInputDTO
from application.usecases.task.dto.output.search_output_dtos import SortTasksOutputDTO

class SortTasksByDateUseCase(BaseUseCase):
    """Use case for sorting tasks by date."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: SortTasksByDateInputDTO) -> SortTasksOutputDTO:
        """
        Sort tasks by date.
        
        Args:
            input_dto: SortTasksByDateInputDTO with sorting parameters
            
        Returns:
            SortTasksOutputDTO with sorted tasks
        """
        try:
            if not isinstance(input_dto.reverse, bool):
                raise ValueError("reverse must be a boolean")
            
            tasks = self._task_repository.get_all()
            sorted_tasks = sorted(tasks, key=lambda task: task.due_date or datetime.min, reverse=input_dto.reverse)
            
            return SortTasksOutputDTO(
                tasks=sorted_tasks,
                success=True,
                message=f"Tasks sorted by date ({'descending' if input_dto.reverse else 'ascending'})",
                sort_criteria=f"date ({'desc' if input_dto.reverse else 'asc'})"
            )
            
        except Exception as e:
            return SortTasksOutputDTO(
                tasks=[],
                success=False,
                message=f"Error sorting tasks by date: {str(e)}",
                sort_criteria=f"date ({'desc' if input_dto.reverse else 'asc'})"
            )