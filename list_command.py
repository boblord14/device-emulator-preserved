from command import Command
from deserializer import deserialize_device_names

class List(Command):
    @staticmethod
    def get_name() -> str:
        return "list"

    @staticmethod
    def get_help() -> str:
        pass

    def is_valid_syntax(self, command: str) -> bool:
        pass

    def execute(self, command: str) -> bool:
        #TODO add formatting
        print(deserialize_device_names())
        return True