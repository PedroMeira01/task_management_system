from datetime import datetime, date
from typing import Dict, Any
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from domain.enums.status import Status

class GenerateTaskStatusReportInputDTO:
    """Input DTO for generating task status report."""
    
    def __init__(self):
        self.timestamp = datetime.now()
    
    def validate(self):
        # No validation needed for this use case
        pass

class GenerateTaskStatusReportOutputDTO:
    """Output DTO for task status report."""
    
    def __init__(self, report_data: Dict[str, Any], success: bool = True, message: str = "Task status report generated successfully"):
        self.report_data = report_data
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class GenerateTaskStatusReportUseCase(BaseUseCase):
    """Use case for generating detailed task status report."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: GenerateTaskStatusReportInputDTO) -> GenerateTaskStatusReportOutputDTO:
        """
        Generate detailed task status report.
        
        Args:
            input_dto: GenerateTaskStatusReportInputDTO
            
        Returns:
            GenerateTaskStatusReportOutputDTO with report data
        """
        try:
            input_dto.validate()
            
            tasks = self._task_repository.get_all()
            total_tasks = len(tasks)
            
            # Count by status
            status_counts = {}
            for status in Status:
                status_counts[status.name] = 0
            
            for task in tasks:
                status_counts[task.status.name] += 1
            
            # Calculate percentages
            status_percentages = {}
            for status, count in status_counts.items():
                percentage = (count / total_tasks * 100) if total_tasks > 0 else 0
                status_percentages[status] = round(percentage, 2)
            
            # Completion rate
            completed_tasks = status_counts.get('COMPLETED', 0)
            completion_rate = round((completed_tasks / total_tasks * 100), 2) if total_tasks > 0 else 0
            
            # Progress analysis
            in_progress_tasks = status_counts.get('IN_PROGRESS', 0)
            pending_tasks = status_counts.get('PENDING', 0)
            
            report_data = {
                'report_type': 'task_status_report',
                'generated_at': datetime.now().isoformat(),
                'summary': {
                    'total_tasks': total_tasks,
                    'completion_rate': completion_rate
                },
                'status_breakdown': {
                    'counts': status_counts,
                    'percentages': status_percentages
                },
                'insights': {
                    'most_common_status': max(status_counts, key=status_counts.get) if status_counts else None,
                    'least_common_status': min(status_counts, key=status_counts.get) if status_counts else None,
                    'active_tasks': in_progress_tasks + pending_tasks,
                    'productivity_score': completion_rate
                }
            }
            
            return GenerateTaskStatusReportOutputDTO(
                report_data=report_data,
                success=True,
                message=f"Task status report generated for {total_tasks} tasks"
            )
            
        except Exception as e:
            return GenerateTaskStatusReportOutputDTO(
                report_data={},
                success=False,
                message=f"Error generating task status report: {str(e)}"
            )