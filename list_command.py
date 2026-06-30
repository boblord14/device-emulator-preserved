from command import Command
from deserializer import deserialize_device_names

class List(Command):
    @staticmethod
    def get_name() -> str:
        return "list"

    @staticmethod
    def get_help() -> str:
        return "Returns a list of all device names. Fails if device.csv doesn't exist."
    
    @staticmethod
    def get_arguments():
        return None

    def execute(self, args: dict) -> str:
        device_names = deserialize_device_names()
        LINE = "-" * 10
        devices_str = '\n'.join(device_names)
        return f"  Devices\n{LINE}\n{devices_str}"