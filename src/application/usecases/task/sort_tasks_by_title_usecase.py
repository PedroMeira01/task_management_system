from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.task.dto.input.search_input_dtos import SortTasksByTitleInputDTO
from application.usecases.task.dto.output.search_output_dtos import SortTasksOutputDTO

class SortTasksByTitleUseCase(BaseUseCase):
    """Use case for sorting tasks by title."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: SortTasksByTitleInputDTO) -> SortTasksOutputDTO:
        """
        Sort tasks by title.
        
        Args:
            input_dto: SortTasksByTitleInputDTO with sorting parameters
            
        Returns:
            SortTasksOutputDTO with sorted tasks
        """
        try:
            if not isinstance(input_dto.reverse, bool):
                raise ValueError("reverse must be a boolean")
            
            tasks = self._task_repository.get_all()
            sorted_tasks = sorted(tasks, key=lambda task: task.title.lower(), reverse=input_dto.reverse)
            
            return SortTasksOutputDTO(
                tasks=sorted_tasks,
                success=True,
                message=f"Tasks sorted by title ({'Z to A' if input_dto.reverse else 'A to Z'})",
                sort_criteria=f"title ({'desc' if input_dto.reverse else 'asc'})"
            )
            
        except Exception as e:
            return SortTasksOutputDTO(
                tasks=[],
                success=False,
                message=f"Error sorting tasks by title: {str(e)}",
                sort_criteria=f"title ({'desc' if input_dto.reverse else 'asc'})"
            )