from commands.command import Command
from commands.argument import Argument
from serialization.deserializer import deserialize_device
from time_retrieval import get_time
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
        arg1 = Argument("device name")

        return [arg1]

    def execute(self, args: dict) -> str:
        device = deserialize_device(args["device name"])
        timestamp = get_time()
        # if timestamp >= pem.ttl:
        #   cert = register_device(device)
        #   
        # elif (timestamp - pem.dateissued()) / (pem.ttl() - pem.dateissued()) >= 2/3:
        #   renew_device(device)

        # hardcoded for now
        count = [{(timestamp-100): 50}, {(timestamp-50): 23}]
        trail_data = {"timestamp": timestamp, "battery": 99, "timestamp_count": count, "firmware_version": ""}
        upload_trail_data(device, trail_data)