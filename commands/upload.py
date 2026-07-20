from commands.command import Command
from commands.argument import Argument
from serialization.deserializer import deserialize_device
from serialization.serializer import serialize_cert
from time_retrieval import get_time
from certificate import register_device, renew_device, upload_trail_data
from cryptography.x509 import load_pem_x509_certificate
import json

class Upload(Command):
    @staticmethod
    def get_name() -> str:
        return "upload"
    
    @staticmethod
    def get_help() -> str:
        return "upload"
    
    @staticmethod
    def get_arguments():
        arg1 = Argument("device name")
        arg2 = Argument("trail data json path")

        return [arg1, arg2]

    def execute(self, args: dict) -> str:
        device = deserialize_device(args["device name"])
        timestamp = get_time()
        
        with open(device.cert_path, "rb") as file:
            pem = load_pem_x509_certificate(file.read())
            if timestamp >= int(pem.not_valid_after_utc.timestamp()):
                response = register_device(device)
                if response.status_code < 200 or response.status_code >= 300:
                    return f"Issue when attempting to reregister device: \'{response.text}\'"
                serialize_cert(response.json()["certificate"], device.cert_path)
            elif (timestamp - int(pem.not_valid_before_utc.timestamp())) / (int(pem.not_valid_after_utc.timestamp()) - int(pem.not_valid_before_utc.timestamp())) >= 2/3:
                response = renew_device(device)
                if response.status_code >= 200 or response.status_code < 300:
                    serialize_cert(response.json()["certificate"], device.cert_path)
        
        trail_data = None
        with open(args["trail data json path"]) as file:
            trail_data = json.load(file)

        response = upload_trail_data(device, trail_data)
        return f"Success with response {response.text}"