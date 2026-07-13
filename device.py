from serialization.serializer import serialize_device, serialize_cert, update_device_cert
class Device:
    def  __init__(self, serial_number: int, device_name: str, cert_path: str):
        self.serial_number: int = serial_number
        self.device_name: str = device_name
        self.cert_path: str = cert_path
    
    def serialize(self):
        serialize_device(self.serial_number, self.device_name, self.cert_path)
    
    def update_cert(self, cert):
        cert_path = f"devices/{self.device_name}.pem"
        if serialize_cert(cert, cert_path):
            self.cert_path = cert_path
            update_device_cert(cert, cert_path)