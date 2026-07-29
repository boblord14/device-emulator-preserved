from trailblazers_device_emulator.commands.command import Command
from trailblazers_device_emulator.commands.argument import Argument
from trailblazers_device_emulator.serialization.deserializer import deserialize_device
from trailblazers_device_emulator.certificate import test_connectivity
import json

class ConnectivityTest(Command):
    @staticmethod
    def get_name() -> str:
        return "conntest"

    @staticmethod
    def get_help() -> str:
        return "Tests that a registered device can connect with the server."
    
    @staticmethod
    def get_arguments():
        arg1 = Argument("device name")
        arg2 = Argument("device data json path")
        return [arg1, arg2]

    def execute(self, args: dict) -> str:
        device = deserialize_device(args["device name"])
        if not device:
            return f"Device \'{args["device name"]}\' not found in device file."

        device_data = None
        with open(args["device data json path"]) as file:
            device_data = json.load(file)

        response = test_connectivity(device, device_data)
        if response.ok:
            return f"Completed connectivity test {response.text}"
        else:
            return f"Issue with connectivity {response.text}"