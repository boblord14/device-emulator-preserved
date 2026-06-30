from command import Command
from serializer import serialize_device

def _generate_serial_number():
    return 0

def _generate_device_id():
    return "0"

class Create(Command):
    @staticmethod
    def get_name() -> str:
        return "create"
    
    @staticmethod
    def get_help() -> str:
        return "create [<serial number>] [<device name>]" \
        "\nCreates data for a new device. If no serial number or device name is specified, a unique one is made automatically." \
        " Registration of the device happens during this command."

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
            

    def execute(self, command: str) -> str:
        if not self.is_valid_syntax(command):
            raise Exception("Invalid syntax")
        
        arguments = command.split(" ")

        serial_number = 0
        if len(arguments) > 1:
            serial_number = int(arguments[1])
        else:
            serial_number = _generate_serial_number()
        
        device_id = ""
        if len(arguments) > 2:
            device_id = arguments[2]
        else:
            device_id = _generate_device_id()

        serial_is_successful = serialize_device(serial_number, device_id, ".")

        return f"Created device {device_id}"