from trailblazers_device_emulator.commands.command import Command
from trailblazers_device_emulator.serialization.serializer import serialize_device, serialize_private_key
from trailblazers_device_emulator.serialization.deserializer import serial_number_is_unique, device_name_is_unique
from trailblazers_device_emulator.commands.argument import Argument
from trailblazers_device_emulator.device import Device
from trailblazers_device_emulator.certificate import register_device
import random
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

def _generate_serial_number() -> str:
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
    
    return str(serial_number)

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
        "Device registration can be suppressed with --no-register."
    
    @staticmethod
    def get_arguments():
        arg1 = Argument("--serial", dest="serial number")
        arg2 = Argument("--name", dest="device name")
        arg3 = Argument("--no-register", dest="no register", action="store_true")

        return [arg1, arg2, arg3]

    def execute(self, args: dict) -> str:
        serial_number = args["serial number"]
        if serial_number == None:
            serial_number = _generate_serial_number()
        
        device_name = args["device name"]
        if device_name == None:
            device_name = _generate_device_name()

        serial_is_successful = serialize_device(serial_number, device_name, ".", ".")

        if serial_is_successful and not args["no register"]:
            device = Device(serial_number, device_name, ".", ".")
            private_key = ec.generate_private_key(ec.SECP256R1())
            response = register_device(device, private_key)

            if response.ok:
                cert = response.json()["certificate"]
                device.update_cert(cert)

                key_dump = private_key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
                device.update_private_key(key_dump)
            else:
                response.raise_for_status()

            return f"Created and registered device {device_name}"
        return f"Created device {device_name}"