from serializer import serialize_device
class Device:
    def  __init__(self, serial_number: int, device_id: str, root_cert_path: str):
        self.serial_number: int = serial_number
        self.device_id: str = device_id
        self.root_cert_path: str = root_cert_path
    
    def serialize(self):
        serialize_device(self.serial_number, self.device_id, self.root_cert_path)