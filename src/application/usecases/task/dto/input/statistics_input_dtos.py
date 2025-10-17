from dataclasses import dataclass
from typing import List  
from domain.entities.task import Task

@dataclass
class GenerateStatisticsInputDTO:
    """Input DTO for generating statistics"""
    tasks: List[Task]

@dataclass
class GetCompletionRateInputDTO:
    """Input DTO for getting completion rate"""  
    tasks: List[Task]

@dataclass
class GetOverdueRateInputDTO:
    """Input DTO for getting overdue rate"""
    tasks: List[Task]

@dataclass
class GetPriorityDistributionInputDTO:
    """Input DTO for getting priority distribution"""
    tasks: List[Task]

@dataclass
class GenerateTaskStatusReportInputDTO:
    """Input DTO for generating task status report"""
    tasks: List[Task]

@dataclass
class GeneratePriorityAnalysisInputDTO:
    """Input DTO for generating priority analysis"""
    tasks: List[Task]
