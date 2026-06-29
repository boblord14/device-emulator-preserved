from abc import ABC, abstractmethod

class Command(ABC):
    @staticmethod
    @abstractmethod
    def get_name(self) -> str:
        """
        Provides the keyword associated with the command.
        
        Returns:
            str: The command keyword.
        """
        pass
    
    @staticmethod
    @abstractmethod
    def get_help(self) -> str:
        """
        Provides the help string associated with the command.

        Returns:
            str: The command's help string.
        """
        pass

    @abstractmethod
    def is_valid_syntax(self, command: str) -> bool:
        """
        Signifies whether the input string has valid syntax for this command.

        Args:
            command (str): The input string to be validated.

        Returns:
            bool: True if the syntax is valid, False otherwise.
        """
        pass

    @abstractmethod
    def execute(self, command: str) -> bool:
        """
        Run the command on the provided input string.

        Args:
            command (str): The input string for which the command should run using

        Returns:
            bool: True if the command was successfully executed, False otherwise.
        """
        pass

