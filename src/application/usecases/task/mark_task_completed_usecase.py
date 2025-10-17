from domain.entities.task import Task
from domain.enums.status import Status
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.task_input_dtos import MarkTaskCompletedInputDTO
from application.usecases.task.dto.output.task_output_dtos import MarkTaskCompletedOutputDTO


class MarkTaskCompletedUseCase(BaseUseCase[MarkTaskCompletedInputDTO, MarkTaskCompletedOutputDTO]):
    """Use case for marking a task as completed"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: MarkTaskCompletedInputDTO) -> MarkTaskCompletedOutputDTO:
        """Execute the mark task completed use case
        
        Args:
            input_dto: Input data for marking task as completed
            
        Returns:
            MarkTaskCompletedOutputDTO: Result of the task completion
        """
        try:
            # Get the task
            task = self._repository.get_by_id(input_dto.task_id)
            if not task:
                return MarkTaskCompletedOutputDTO(
                    success=False,
                    message=f"Tarefa com ID {input_dto.task_id} não encontrada"
                )
            
            # Mark as completed
            task.change_status(Status.COMPLETED)
            
            # Save the updated task
            success = self._repository.save_all([task])
            
            if success:
                return MarkTaskCompletedOutputDTO(
                    success=True,
                    message="Tarefa marcada como concluída!",
                    task=task
                )
            else:
                return MarkTaskCompletedOutputDTO(
                    success=False,
                    message="Erro ao salvar tarefa concluída"
                )
                
        except Exception as e:
            return MarkTaskCompletedOutputDTO(
                success=False,
                message=f"Erro inesperado ao marcar tarefa como concluída: {str(e)}"
            )