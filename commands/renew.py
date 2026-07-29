from commands.command import Command
from commands.argument import Argument
from serialization.deserializer import deserialize_device
from serialization.serializer import serialize_cert
from certificate import renew_device

class Renew(Command):
    @staticmethod
    def get_name() -> str:
        return "renew"
    
    @staticmethod
    def get_help() -> str:
        return "Renew the given device's certificate."
    
    @staticmethod
    def get_arguments():
        arg1 = Argument("device name")
        arg3 = Argument("--expiration", dest="force renew",  action="store_true")

        return [arg1]

    def execute(self, args: dict) -> str:
        device = deserialize_device(args["device name"])
        if not device:
            return f"Device \'{args["device name"]}\' not found in device file."
        
        response = renew_device(device)
        if response.status_code >= 200 or response.status_code < 300:
            if "certificate" not in response.json():
                print(f"Certificate not found in returned json: {response.text}")
            else:
                serialize_cert(response.json()["certificate"], device.cert_path)

        return f"Sucessfully renewed device \'{device.device_name}\'"