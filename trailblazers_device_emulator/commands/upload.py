from trailblazers_device_emulator.commands.command import Command
from trailblazers_device_emulator.commands.argument import Argument
from trailblazers_device_emulator.serialization.deserializer import deserialize_device
from trailblazers_device_emulator.serialization.serializer import serialize_cert
from trailblazers_device_emulator.time_retrieval import get_time
from trailblazers_device_emulator.certificate import register_device, renew_device, upload_trail_data
from cryptography.x509 import load_pem_x509_certificate
from cryptography.hazmat.primitives.serialization import load_pem_private_key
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
        arg3 = Argument("--force-renew", dest="force renew",  action="store_true")
        arg4 = Argument("--force-reregister", dest="force reregister", action="store_true")

        return [arg1, arg2, arg3, arg4]

    def execute(self, args: dict) -> str:
        device = deserialize_device(args["device name"])
        if not device:
            return f"Device \'{args["device name"]}\' not found in device file."
        
        timestamp = get_time()
        
        with open(device.cert_path, "rb") as file:
            pem = load_pem_x509_certificate(file.read())

            pem_start = int(pem.not_valid_before_utc.timestamp())
            pem_end = int(pem.not_valid_after_utc.timestamp())

            if args["force reregister"] or timestamp >= pem_end:
                private_key = None
                with open(device.pk_path, "rb") as keyfile:
                    private_key = load_pem_private_key(keyfile.read(), password=None)
                response = register_device(device, private_key)
                if response.status_code < 200 or response.status_code >= 300:
                    return f"Issue when attempting to reregister device: \'{response.text}\'"
                if "certificate" not in response.json():
                    print(f"Certificate not found in returned json: {response.text}")
                else:
                    serialize_cert(response.json()["certificate"], device.cert_path)
            elif args["force renew"] or (timestamp - pem_start) / (pem_end - pem_start) >= 2/3:
                response = renew_device(device)
                if response.status_code >= 200 or response.status_code < 300:
                    if "certificate" not in response.json():
                        print(f"Certificate not found in returned json: {response.text}")
                    else:
                        serialize_cert(response.json()["certificate"], device.cert_path)
        
        trail_data = None
        with open(args["trail data json path"]) as file:
            trail_data = json.load(file)

        response = upload_trail_data(device, trail_data)
        return f"Success with response {response.text}"