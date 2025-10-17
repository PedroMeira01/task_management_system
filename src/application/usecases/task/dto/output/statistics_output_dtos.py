from dataclasses import dataclass
from typing import Dict, Optional
from datetime import datetime


@dataclass
class StatisticsOutputDTO:
    """Output DTO for task statistics"""
    success: bool
    message: str
    total_tasks: int = 0
    status_count: Dict[str, int] = None
    status_percentage: Dict[str, float] = None
    priority_count: Dict[str, int] = None
    category_count: Dict[str, int] = None
    overdue_count: int = 0
    completion_rate: float = 0.0
    overdue_rate: float = 0.0
    average_days_to_complete: float = 0.0
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.status_count is None:
            self.status_count = {}
        if self.status_percentage is None:
            self.status_percentage = {}
        if self.priority_count is None:
            self.priority_count = {}
        if self.category_count is None:
            self.category_count = {}


@dataclass
class CompletionRateOutputDTO:
    """Output DTO for completion rate"""
    success: bool
    message: str
    completion_rate: float = 0.0
    completed_tasks: int = 0
    total_tasks: int = 0
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class PriorityDistributionOutputDTO:
    """Output DTO for priority distribution"""
    success: bool
    message: str
    priority_distribution: Dict[str, float] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.priority_distribution is None:
            self.priority_distribution = {}


@dataclass
class TaskStatusReportOutputDTO:
    """Output DTO for task status report"""
    success: bool
    message: str
    report_data: Dict = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.report_data is None:
            self.report_data = {}


@dataclass
class PriorityAnalysisOutputDTO:
    """Output DTO for priority analysis"""
    success: bool
    message: str
    analysis_data: Dict = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.analysis_data is None:
            self.analysis_data = {}