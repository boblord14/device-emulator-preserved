from commands.command import Command
from serialization.deserializer import serial_number_is_unique, device_name_is_unique
from serialization.serializer import serialize_device
from commands.argument import Argument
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
    serial_number = random.randrange(MIN_RANGE, MAX_RANGE)
    
    while not serial_number_is_unique(serial_number):
        serial_number = random.randrange(MIN_RANGE, MAX_RANGE)
    
    return serial_number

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
    name = f"{number:010d}"

    while not device_name_is_unique(name):
        number = random.randrange(MIN_RANGE, MAX_RANGE)
        name = f"{number:010d}"

    return name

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
        arg1 = Argument("--serial", argtype=int, dest="serial number")
        arg2 = Argument("--name", dest="device name")

        return [arg1, arg2]

    def execute(self, args: dict) -> str:
        serial_number = args["serial number"]
        if serial_number == None:
            serial_number = _generate_serial_number()
        
        device_name = args["device name"]
        if device_name == None:
            device_name = _generate_device_name()

        serial_is_successful = serialize_device(serial_number, device_name, ".")

        return f"Created device {device_name}"