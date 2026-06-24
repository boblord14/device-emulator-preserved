from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    @property
    def get_name() -> str:
        pass
    
    @abstractmethod
    @property
    def get_help() -> str:
        pass

    @abstractmethod
    def is_valid_syntax(command: str) -> bool:
        pass

    @abstractmethod
    def execute(command: str) -> bool:
        pass

