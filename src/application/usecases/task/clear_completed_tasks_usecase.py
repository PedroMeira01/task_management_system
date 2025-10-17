from domain.enums.status import Status
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.task_input_dtos import ClearCompletedTasksInputDTO
from application.usecases.task.dto.output.task_output_dtos import ClearCompletedTasksOutputDTO


class ClearCompletedTasksUseCase(BaseUseCase[ClearCompletedTasksInputDTO, ClearCompletedTasksOutputDTO]):
    """Use case for clearing all completed tasks"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: ClearCompletedTasksInputDTO) -> ClearCompletedTasksOutputDTO:
        """Execute the clear completed tasks use case
        
        Args:
            input_dto: Input data for clearing completed tasks
            
        Returns:
            ClearCompletedTasksOutputDTO: Result of the clearing operation
        """
        try:
            # Get all completed tasks
            completed_tasks = self._repository.find_by_status(Status.COMPLETED)
            
            if not completed_tasks:
                return ClearCompletedTasksOutputDTO(
                    success=True,
                    message="Nenhuma tarefa concluída encontrada para remover",
                    removed_count=0
                )
            
            # Remove completed tasks
            removed_count = 0
            removed_task_ids = []
            
            for task in completed_tasks:
                if self._repository.delete_by_id(task.id):
                    removed_count += 1
                    removed_task_ids.append(task.id)
            
            if removed_count > 0:
                return ClearCompletedTasksOutputDTO(
                    success=True,
                    message=f"{removed_count} tarefa(s) concluída(s) removida(s)!",
                    removed_count=removed_count,
                    removed_task_ids=removed_task_ids
                )
            else:
                return ClearCompletedTasksOutputDTO(
                    success=False,
                    message="Erro ao remover tarefas concluídas"
                )
                
        except Exception as e:
            return ClearCompletedTasksOutputDTO(
                success=False,
                message=f"Erro inesperado ao limpar tarefas concluídas: {str(e)}"
            )