from commands.command import Command
from commands.argument import Argument

class Upload(Command):
    @staticmethod
    def get_name() -> str:
        return "upload"
    
    @staticmethod
    def get_help() -> str:
        return "upload"
    
    @staticmethod
    def get_arguments():
        return None

    def execute(self, args: dict) -> str:
        pass