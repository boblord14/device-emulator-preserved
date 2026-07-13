from commands.command import Command
from commands.argument import Argument
from serialization.deserializer import deserialize_device
from time_retrieval import time
from certificate import register_device, renew_device, upload_trail_data

class Upload(Command):
    @staticmethod
    def get_name() -> str:
        return "upload"
    
    @staticmethod
    def get_help() -> str:
        return "upload"
    
    @staticmethod
    def get_arguments():
        return None

    def execute(self, args: dict) -> str:
        device = deserialize_device(args["device name"])
        timestamp = time()
        # if timestamp >= pem.ttl:
        #   cert = register_device(device)
        #   
        # elif (timestamp - pem.dateissued()) / (pem.ttl() - pem.dateissued()) >= 2/3:
        #   renew_device(device)
        upload_trail_data(device, args["trail data"])