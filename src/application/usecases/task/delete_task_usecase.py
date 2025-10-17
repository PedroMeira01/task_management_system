from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.task_input_dtos import DeleteTaskInputDTO
from application.usecases.task.dto.output.task_output_dtos import DeleteTaskOutputDTO


class DeleteTaskUseCase(BaseUseCase[DeleteTaskInputDTO, DeleteTaskOutputDTO]):
    """Use case for deleting a task"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: DeleteTaskInputDTO) -> DeleteTaskOutputDTO:
        """Execute the delete task use case
        
        Args:
            input_dto: Input data for task deletion
            
        Returns:
            DeleteTaskOutputDTO: Result of the task deletion
        """
        try:
            # Check if task exists
            if not self._repository.exists(input_dto.task_id):
                return DeleteTaskOutputDTO(
                    success=False,
                    message=f"Tarefa com ID {input_dto.task_id} não encontrada"
                )
            
            # Delete the task
            success = self._repository.delete_by_id(input_dto.task_id)
            
            if success:
                return DeleteTaskOutputDTO(
                    success=True,
                    message="Tarefa removida com sucesso!",
                    deleted_task_id=input_dto.task_id
                )
            else:
                return DeleteTaskOutputDTO(
                    success=False,
                    message="Erro ao remover tarefa"
                )
                
        except Exception as e:
            return DeleteTaskOutputDTO(
                success=False,
                message=f"Erro inesperado ao remover tarefa: {str(e)}"
            )