from abc import ABC, abstractmethod
from typing import TypeVar, Generic

# Type variables for input and output DTOs
InputDTO = TypeVar('InputDTO')
OutputDTO = TypeVar('OutputDTO')


class BaseUseCase(ABC, Generic[InputDTO, OutputDTO]):

    @abstractmethod
    def execute(self, input_dto: InputDTO) -> OutputDTO:
        pass