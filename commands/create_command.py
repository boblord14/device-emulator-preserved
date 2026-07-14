from commands.command import Command
from serialization.serializer import serialize_device
from commands.argument import Argument
from device import Device
from certificate import register_device
import random

def _generate_serial_number() -> int:
    """
    Generates a random 10 digit integer to be used as a serial number.

    Returns:
        int: 10 digit number between 0 and 9999999999.
    """
    MIN_RANGE = 0
    MAX_RANGE = 9999999999
    random.seed()
    return random.randrange(MIN_RANGE, MAX_RANGE)

def _generate_device_name() -> str:
    """
    Generates a string using a random 10 digit integer to be used as a device name.

    Returns:
        str: 10 character string of numbers between 0000000000 and 9999999999.
    """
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
        "\nCreates data for a new device in \'device.csv\'. " \
        "If \'device.csv\' does not exist, it will be automatically " \
        "created and populated with the appropriate header. " \
        "If no serial number or device name is specified, a 10 digit one is made randomly. " \
        "Device registration is not currently implemented but it will take place during this command."
    
    @staticmethod
    def get_arguments():
        arg1 = Argument("serial number", nargs='?', argtype=int)
        arg2 = Argument("device name", nargs='?')

        return [arg1, arg2]

    def execute(self, args: dict) -> str:
        serial_number = args["serial number"]
        if serial_number == None:
            serial_number = _generate_serial_number()
        
        device_name = args["device name"]
        if device_name == None:
            device_name = _generate_device_name()

        serial_is_successful = serialize_device(serial_number, device_name, ".")

        if serial_is_successful:
            device = Device(serial_number, device_name, ".")
            response = register_device(device)

            if response.ok:
                cert = response["certificate"]
                device.update_cert(cert)
            else:
                response.raise_for_status()

        return f"Created and registered device {device_name}"