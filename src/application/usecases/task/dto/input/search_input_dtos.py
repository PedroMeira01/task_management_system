from dataclasses import dataclass
from typing import Optional
from datetime import date
from domain.enums.priority import Priority
from domain.enums.status import Status


@dataclass
class SearchTasksByTitleInputDTO:
    """Input DTO for searching tasks by title"""
    search_term: str


@dataclass
class FilterTasksByStatusInputDTO:
    """Input DTO for filtering tasks by status"""
    status: Status


@dataclass
class FilterTasksByPriorityInputDTO:
    """Input DTO for filtering tasks by priority"""
    priority: Priority


@dataclass
class FilterTasksByCategoryInputDTO:
    """Input DTO for filtering tasks by category"""
    category: str


@dataclass
class GetOverdueTasksInputDTO:
    """Input DTO for getting overdue tasks"""
    reference_date: Optional[date] = None


@dataclass
class SortTasksInputDTO:
    """Input DTO for sorting tasks"""
    criterion: str  # "created_at", "title", "priority", "category", "due_date"
    reverse: bool = False


@dataclass
class GetCategoriesInputDTO:
    """Input DTO for getting all categories"""
    pass


@dataclass
class SearchByMultipleCriteriaInputDTO:
    """Input DTO for searching by multiple criteria"""
    title_contains: Optional[str] = None
    status: Optional[Status] = None
    priority: Optional[Priority] = None
    category: Optional[str] = None
    overdue_only: Optional[bool] = None


@dataclass
class SortTasksByDateInputDTO:
    """Input DTO for sorting tasks by date"""
    reverse: bool = False


@dataclass
class SortTasksByPriorityInputDTO:
    """Input DTO for sorting tasks by priority"""
    reverse: bool = False


@dataclass
class SortTasksByTitleInputDTO:
    """Input DTO for sorting tasks by title"""
    reverse: bool = False


@dataclass
class ExportTasksToJsonInputDTO:
    """Input DTO for exporting tasks to JSON"""
    filepath: Optional[str] = None


@dataclass
class ExportTasksToCsvInputDTO:
    """Input DTO for exporting tasks to CSV"""
    filepath: Optional[str] = None


@dataclass
class CreateBackupInputDTO:
    """Input DTO for creating backup"""
    filename: Optional[str] = None


@dataclass
class GetAllCategoriesInputDTO:
    """Input DTO for getting all categories"""
    pass


@dataclass
class GetTaskCountInputDTO:
    """Input DTO for getting task count"""
    pass


@dataclass
class SearchTasksMultipleCriteriaInputDTO:
    """Input DTO for multiple criteria search"""
    criteria: dict