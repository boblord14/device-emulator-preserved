from command import Command
from serializer import serialize_device
from argument import Argument
import random

def _generate_serial_number():
    MIN_RANGE = 0
    MAX_RANGE = 9999999999
    random.seed()
    return random.randrange(MIN_RANGE, MAX_RANGE)

def _generate_device_id():
    MIN_RANGE = 0
    MAX_RANGE = 9999999999
    random.seed()
    number = random.randrange(MIN_RANGE, MAX_RANGE)

    # pad the given number with 0s so it's always 10 characters long
    return f"{number:010d}"

class Create(Command):
    @staticmethod
    def get_name() -> str:
        return "create"
    
    @staticmethod
    def get_help() -> str:
        return "create [<serial number>] [<device name>]" \
        "\nCreates data for a new device. If no serial number or device name is specified, a unique one is made automatically." \
        " Registration of the device happens during this command."
    
    @staticmethod
    def get_arguments():
        arg1 = Argument("serial number", nargs='?')
        arg2 = Argument("device id", nargs='?')

        return [arg1, arg2]

    def is_valid_syntax(self, command: str) -> bool:
        arguments = command.lower().split(" ")

        if arguments[0] != Create.get_name():
            return False
        
        if len(arguments) > 1:
            for arg in arguments[1:]:
                if arg[0] != "-":
                    if not arg.isdigit():
                        # Provided value for serial number is not an integer
                        return False
                    break
        
        MAX_ARGS = 3

        if len(arguments) > MAX_ARGS:
            non_option_arguments_count = 0

            for arg in arguments:
                if arg[0] != "-":
                    non_option_arguments_count += 1

            if non_option_arguments_count > MAX_ARGS:
                # More arguments provided than the maximum amount
                return False
        
        return True
            

    def execute(self, args: dict) -> str:
        serial_number = args["serial number"]
        if serial_number == None:
            serial_number = _generate_serial_number()
        
        device_id = args["device id"]
        if device_id == None:
            device_id = _generate_device_id()

        serial_is_successful = serialize_device(serial_number, device_id, ".")

        return f"Created device {device_id}"