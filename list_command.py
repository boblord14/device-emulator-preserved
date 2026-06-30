from command import Command
from deserializer import deserialize_device_names

class List(Command):
    @staticmethod
    def get_name() -> str:
        return "list"

    @staticmethod
    def get_help() -> str:
        return "Returns a list of all device names. Fails if device.csv doesn't exist."

    def is_valid_syntax(self, command: str) -> bool:
        return True

    def execute(self, command: str) -> str:
        device_names = deserialize_device_names()
        return f"  Devices\n{"-" * 10}\n{"\n".join(device_names)}"