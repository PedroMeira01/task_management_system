from datetime import date
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.search_input_dtos import GetOverdueTasksInputDTO
from application.usecases.task.dto.output.search_output_dtos import SearchTasksOutputDTO


class GetOverdueTasksUseCase(BaseUseCase[GetOverdueTasksInputDTO, SearchTasksOutputDTO]):
    """Use case for getting overdue tasks"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: GetOverdueTasksInputDTO) -> SearchTasksOutputDTO:
        """Execute the get overdue tasks use case
        
        Args:
            input_dto: Input data for getting overdue tasks
            
        Returns:
            SearchTasksOutputDTO: Result containing overdue tasks
        """
        try:
            # Use provided date or current date
            reference_date = input_dto.reference_date or date.today()
            
            # Get overdue tasks
            tasks = self._repository.find_overdue_tasks(reference_date)
            
            if tasks:
                message = f"Encontradas {len(tasks)} tarefa(s) vencida(s)"
            else:
                message = "Nenhuma tarefa vencida encontrada"
            
            return SearchTasksOutputDTO(
                success=True,
                message=message,
                tasks=tasks,
                search_criteria=f"vencidas até {reference_date.strftime('%d/%m/%Y')}"
            )
                
        except Exception as e:
            return SearchTasksOutputDTO(
                success=False,
                message=f"Erro ao buscar tarefas vencidas: {str(e)}",
                search_criteria="tarefas vencidas"
            )