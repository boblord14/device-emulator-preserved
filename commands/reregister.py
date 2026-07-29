from commands.command import Command
from commands.argument import Argument
from serialization.deserializer import deserialize_device
from serialization.serializer import serialize_cert
from certificate import register_device
from cryptography.hazmat.primitives.serialization import load_pem_private_key

class Reregister(Command):
    @staticmethod
    def get_name() -> str:
        return "reregister"
    
    @staticmethod
    def get_help() -> str:
        return "Reregister the given device and replace its current certificate."
    
    @staticmethod
    def get_arguments():
        arg1 = Argument("device name")
        arg2 = Argument("--expiration", dest="expiration")

        return [arg1, arg2]

    def execute(self, args: dict) -> str:
        device = deserialize_device(args["device name"])
        if not device:
            return f"Device \'{args["device name"]}\' not found in device file."
        
        private_key = None
        with open(device.pk_path, "rb") as keyfile:
            private_key = load_pem_private_key(keyfile.read(), password=None)
        response = register_device(device, private_key, args["expiration"])
        if not response.ok:
            return f"Issue when attempting to reregister device: \'{response.text}\'"
        if "certificate" not in response.json():
            print(f"Certificate not found in returned json: {response.text}")
        else:
            serialize_cert(response.json()["certificate"], device.cert_path)
        
        return f"Device \'{device.device_name}\' was successfully reregistered."