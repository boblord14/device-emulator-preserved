from commands.command import Command
from commands.argument import Argument
from serialization.deserializer import deserialize_device
from serialization.serializer import serialize_cert
from time_retrieval import get_time
from certificate import register_device, renew_device, upload_trail_data
from cryptography.x509 import load_pem_x509_certificate
from cryptography.hazmat.primitives.serialization import load_pem_private_key
import json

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