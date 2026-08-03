from abc import ABC, abstractmethod

class Command(ABC):
    @staticmethod
    @abstractmethod
    def get_name() -> str:
        """
        Provides the keyword associated with the command.
        
        Returns:
            str: The command keyword.
        """
        pass
    
    @staticmethod
    @abstractmethod
    def get_help() -> str:
        """
        Provides the help string associated with the command.

        Returns:
            str: The command's help string.
        """
        pass

    @staticmethod
    @abstractmethod
    def get_arguments():
        """
        Gets the arguments for the given command to be used in creation of the parser.

        Returns:
            Argument[]: A list of arguments the command uses when it is called.
        """
        pass

    @abstractmethod
    def execute(self, args: dict) -> str:
        """
        Run the command on the provided input string.

        Args:
            args (dict[str, str]): A dictionary of the command's arguments as keys and
                                   the values entered by the user as the dictionary values.

        Returns:
            str: Appropriate message response associated with execution of the command.
        """
        pass