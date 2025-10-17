from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.search_input_dtos import FilterTasksByStatusInputDTO
from application.usecases.task.dto.output.search_output_dtos import SearchTasksOutputDTO


class FilterTasksByStatusUseCase(BaseUseCase[FilterTasksByStatusInputDTO, SearchTasksOutputDTO]):
    """Use case for filtering tasks by status"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: FilterTasksByStatusInputDTO) -> SearchTasksOutputDTO:
        """Execute the filter tasks by status use case
        
        Args:
            input_dto: Input data for filtering tasks by status
            
        Returns:
            SearchTasksOutputDTO: Result containing filtered tasks
        """
        try:
            # Filter tasks by status
            tasks = self._repository.find_by_status(input_dto.status)
            
            return SearchTasksOutputDTO(
                success=True,
                message=f"Encontradas {len(tasks)} tarefa(s) com status '{input_dto.status.value}'",
                tasks=tasks,
                search_criteria=f"status = {input_dto.status.value}"
            )
                
        except Exception as e:
            return SearchTasksOutputDTO(
                success=False,
                message=f"Erro ao filtrar tarefas por status: {str(e)}",
                search_criteria=f"status = {input_dto.status.value}"
            )