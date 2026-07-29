from trailblazers_device_emulator.serialization.serializer import serialize_device, serialize_cert, update_device_cert, serialize_private_key, update_device_key
class Device:
    def  __init__(self, serial_number: str, device_name: str, cert_path: str, pk_path: str):
        self.serial_number: str = serial_number
        self.device_name: str = device_name
        self.cert_path: str = cert_path
        self.pk_path: str = pk_path
    
    def serialize(self):
        serialize_device(self.serial_number, self.device_name, self.cert_path)
    
    def update_cert(self, cert):
        cert_path = f"certs/{self.device_name}.pem"
        cert_is_serialized = serialize_cert(cert, cert_path)
        if cert_is_serialized:
            self.cert_path = cert_path
            update_device_cert(self.device_name, cert_path)
    
    def update_private_key(self, private_key):
        pk_path = f"keys/{self.device_name}.pem"
        key_is_serialized = serialize_private_key(private_key, pk_path)
        if key_is_serialized:
            self.pk_path = pk_path
            update_device_key(self.device_name, self.pk_path)