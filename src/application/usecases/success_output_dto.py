from dataclasses import dataclass
from typing import Any, Optional
from .base_output_dto import BaseOutputDTO


@dataclass
class SuccessOutputDTO(BaseOutputDTO):
    """Standard success output DTO"""
    data: Optional[Any] = None
    success: bool = True