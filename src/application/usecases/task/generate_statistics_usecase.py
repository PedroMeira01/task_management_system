from collections import Counter
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.statistics_input_dtos import GenerateStatisticsInputDTO
from application.usecases.task.dto.output.statistics_output_dtos import StatisticsOutputDTO


class GenerateStatisticsUseCase(BaseUseCase[GenerateStatisticsInputDTO, StatisticsOutputDTO]):
    """Use case for generating comprehensive task statistics"""
    
    def execute(self, input_dto: GenerateStatisticsInputDTO) -> StatisticsOutputDTO:
        """Execute the generate statistics use case
        
        Args:
            input_dto: Input data containing tasks for analysis
            
        Returns:
            StatisticsOutputDTO: Comprehensive statistics about the tasks
        """
        try:
            tasks = input_dto.tasks
            
            if not tasks:
                return StatisticsOutputDTO(
                    success=True,
                    message="Nenhuma tarefa disponível para gerar estatísticas",
                    total_tasks=0
                )
            
            total_tasks = len(tasks)
            
            # Count by status
            status_count = dict(Counter(task.status.value for task in tasks))
            status_percentage = {
                status: (count / total_tasks) * 100 
                for status, count in status_count.items()
            }
            
            # Count by priority
            priority_count = dict(Counter(task.priority.value for task in tasks))
            
            # Count by category
            category_count = dict(Counter(task.category for task in tasks))
            
            # Count overdue tasks
            overdue_count = len([task for task in tasks if task.is_overdue()])
            
            # Calculate rates
            completed_tasks = [task for task in tasks if task.status.is_completed()]
            completion_rate = (len(completed_tasks) / total_tasks) * 100
            overdue_rate = (overdue_count / total_tasks) * 100
            
            # Calculate average days to complete
            completed_with_dates = [
                task for task in completed_tasks 
                if task.completed_at
            ]
            
            if completed_with_dates:
                total_days = sum(
                    (task.completed_at - task.created_at).days 
                    for task in completed_with_dates
                )
                average_days = total_days / len(completed_with_dates)
            else:
                average_days = 0.0
            
            return StatisticsOutputDTO(
                success=True,
                message=f"Estatísticas geradas para {total_tasks} tarefas",
                total_tasks=total_tasks,
                status_count=status_count,
                status_percentage=status_percentage,
                priority_count=priority_count,
                category_count=category_count,
                overdue_count=overdue_count,
                completion_rate=completion_rate,
                overdue_rate=overdue_rate,
                average_days_to_complete=average_days
            )
                
        except Exception as e:
            return StatisticsOutputDTO(
                success=False,
                message=f"Erro ao gerar estatísticas: {str(e)}"
            )