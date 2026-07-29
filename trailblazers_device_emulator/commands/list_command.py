from trailblazers_device_emulator.commands.command import Command
from trailblazers_device_emulator.serialization.deserializer import deserialize_device_names, header_is_valid

class List(Command):
    @staticmethod
    def get_name() -> str:
        return "list"

    @staticmethod
    def get_help() -> str:
        return "Returns a list of all device names. No list is made if \'device.csv\' doesn't exist."
    
    @staticmethod
    def get_arguments():
        return None

    def execute(self, args: dict) -> str:
        FILEPATH = "device.csv"
        try:
            if not header_is_valid(FILEPATH):
                return "Incorrectly formatted device file. Delete it and make a new one with the create command."
            device_names = deserialize_device_names(FILEPATH)
        except FileNotFoundError as e:
            return f"No devices found. Try using the create command to create one. (There was no device file at \'{FILEPATH}\')"
        
        LINE = "-" * 10
        devices_str = "\n".join(device_names)
        return f"  Devices\n{LINE}\n{devices_str}"