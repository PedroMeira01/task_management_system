from domain.entities.task import Task
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.task_input_dtos import UpdateTaskInputDTO
from application.usecases.task.dto.output.task_output_dtos import UpdateTaskOutputDTO


class UpdateTaskUseCase(BaseUseCase[UpdateTaskInputDTO, UpdateTaskOutputDTO]):
    """Use case for updating an existing task"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: UpdateTaskInputDTO) -> UpdateTaskOutputDTO:
        """Execute the update task use case
        
        Args:
            input_dto: Input data for task update
            
        Returns:
            UpdateTaskOutputDTO: Result of the task update
        """
        try:
            # Check if task exists
            existing_task = self._repository.get_by_id(input_dto.task_id)
            if not existing_task:
                return UpdateTaskOutputDTO(
                    success=False,
                    message=f"Tarefa com ID {input_dto.task_id} não encontrada"
                )
            
            # Update the task
            updated_task = existing_task.update(
                title=input_dto.title,
                description=input_dto.description,
                category=input_dto.category,
                priority=input_dto.priority,
                due_date=input_dto.due_date
            )
            
            # Save the updated task
            success = self._repository.save_all([updated_task])
            
            if success:
                return UpdateTaskOutputDTO(
                    success=True,
                    message="Tarefa atualizada com sucesso!",
                    task=updated_task
                )
            else:
                return UpdateTaskOutputDTO(
                    success=False,
                    message="Erro ao salvar tarefa atualizada"
                )
                
        except Exception as e:
            return UpdateTaskOutputDTO(
                success=False,
                message=f"Erro inesperado ao atualizar tarefa: {str(e)}"
            )