from dataclasses import dataclass
from typing import Any, Dict, Optional
from .base_output_dto import BaseOutputDTO


@dataclass
class ErrorOutputDTO(BaseOutputDTO):
    """Standard error output DTO"""
    error_code: Optional[str] = None
    error_details: Optional[Dict[str, Any]] = None
    success: bool = False