from datetime import datetime, timedelta
from typing import Dict, Any, List
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from domain.enums.priority import Priority

class GeneratePriorityAnalysisInputDTO:
    """Input DTO for generating priority analysis."""
    
    def __init__(self):
        self.timestamp = datetime.now()
    
    def validate(self):
        # No validation needed for this use case
        pass

class GeneratePriorityAnalysisOutputDTO:
    """Output DTO for priority analysis."""
    
    def __init__(self, analysis_data: Dict[str, Any], success: bool = True, message: str = "Priority analysis generated successfully"):
        self.analysis_data = analysis_data
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class GeneratePriorityAnalysisUseCase(BaseUseCase):
    """Use case for generating detailed priority analysis."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: GeneratePriorityAnalysisInputDTO) -> GeneratePriorityAnalysisOutputDTO:
        """
        Generate detailed priority analysis.
        
        Args:
            input_dto: GeneratePriorityAnalysisInputDTO
            
        Returns:
            GeneratePriorityAnalysisOutputDTO with analysis data
        """
        try:
            input_dto.validate()
            
            tasks = self._task_repository.get_all()
            total_tasks = len(tasks)
            
            # Count by priority
            priority_counts = {}
            priority_completed = {}
            priority_overdue = {}
            
            for priority in Priority:
                priority_counts[priority.name] = 0
                priority_completed[priority.name] = 0
                priority_overdue[priority.name] = 0
            
            current_date = datetime.now()
            
            for task in tasks:
                priority_name = task.priority.name
                priority_counts[priority_name] += 1
                
                # Check if completed
                if task.status.name == 'COMPLETED':
                    priority_completed[priority_name] += 1
                
                # Check if overdue
                if (task.due_date and 
                    task.due_date < current_date and 
                    task.status.name != 'COMPLETED'):
                    priority_overdue[priority_name] += 1
            
            # Calculate completion rates by priority
            priority_completion_rates = {}
            for priority in Priority:
                priority_name = priority.name
                total_for_priority = priority_counts[priority_name]
                completed_for_priority = priority_completed[priority_name]
                
                if total_for_priority > 0:
                    completion_rate = (completed_for_priority / total_for_priority) * 100
                    priority_completion_rates[priority_name] = round(completion_rate, 2)
                else:
                    priority_completion_rates[priority_name] = 0
            
            # Calculate percentages
            priority_percentages = {}
            for priority in Priority:
                priority_name = priority.name
                count = priority_counts[priority_name]
                percentage = (count / total_tasks * 100) if total_tasks > 0 else 0
                priority_percentages[priority_name] = round(percentage, 2)
            
            # Priority insights
            high_priority_tasks = priority_counts.get('HIGH', 0) + priority_counts.get('URGENT', 0)
            low_priority_tasks = priority_counts.get('LOW', 0) + priority_counts.get('MEDIUM', 0)
            
            most_common_priority = max(priority_counts, key=priority_counts.get) if priority_counts else None
            most_overdue_priority = max(priority_overdue, key=priority_overdue.get) if any(priority_overdue.values()) else None
            
            analysis_data = {
                'analysis_type': 'priority_analysis',
                'generated_at': datetime.now().isoformat(),
                'summary': {
                    'total_tasks': total_tasks,
                    'high_priority_tasks': high_priority_tasks,
                    'low_priority_tasks': low_priority_tasks
                },
                'priority_breakdown': {
                    'counts': priority_counts,
                    'percentages': priority_percentages,
                    'completion_rates': priority_completion_rates,
                    'overdue_counts': priority_overdue
                },
                'insights': {
                    'most_common_priority': most_common_priority,
                    'most_overdue_priority': most_overdue_priority,
                    'high_priority_focus': round((high_priority_tasks / total_tasks * 100), 2) if total_tasks > 0 else 0,
                    'recommendations': self._generate_recommendations(priority_counts, priority_completion_rates, priority_overdue)
                }
            }
            
            return GeneratePriorityAnalysisOutputDTO(
                analysis_data=analysis_data,
                success=True,
                message=f"Priority analysis generated for {total_tasks} tasks"
            )
            
        except Exception as e:
            return GeneratePriorityAnalysisOutputDTO(
                analysis_data={},
                success=False,
                message=f"Error generating priority analysis: {str(e)}"
            )
    
    def _generate_recommendations(self, counts: Dict[str, int], completion_rates: Dict[str, float], overdue: Dict[str, int]) -> List[str]:
        """Generate recommendations based on priority analysis."""
        recommendations = []
        
        # High priority overdue tasks
        urgent_overdue = overdue.get('URGENT', 0)
        high_overdue = overdue.get('HIGH', 0)
        
        if urgent_overdue > 0:
            recommendations.append(f"Critical: {urgent_overdue} urgent tasks are overdue - immediate attention required")
        
        if high_overdue > 0:
            recommendations.append(f"Warning: {high_overdue} high priority tasks are overdue")
        
        # Low completion rates for high priority
        urgent_completion = completion_rates.get('URGENT', 0)
        high_completion = completion_rates.get('HIGH', 0)
        
        if urgent_completion < 50 and counts.get('URGENT', 0) > 0:
            recommendations.append("Low completion rate for urgent tasks - consider resource reallocation")
        
        if high_completion < 70 and counts.get('HIGH', 0) > 0:
            recommendations.append("Consider breaking down high priority tasks into smaller, manageable chunks")
        
        # Too many high priority tasks
        total_high_priority = counts.get('URGENT', 0) + counts.get('HIGH', 0)
        total_tasks = sum(counts.values())
        
        if total_tasks > 0 and (total_high_priority / total_tasks) > 0.5:
            recommendations.append("Consider reviewing priority assignments - too many high priority tasks may reduce focus")
        
        if not recommendations:
            recommendations.append("Priority distribution looks balanced - maintain current approach")
        
        return recommendations