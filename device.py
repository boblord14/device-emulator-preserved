from serialization.serializer import serialize_device
class Device:
    def  __init__(self, serial_number: int, device_name: str, cert_path: str):
        self.serial_number: int = serial_number
        self.device_name: str = device_name
        self.cert_path: str = cert_path
    
    def serialize(self):
        serialize_device(self.serial_number, self.device_name, self.cert_path)