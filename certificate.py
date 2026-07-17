from time_retrieval import get_time
from device import Device
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography import x509
from cryptography.x509.oid import NameOID
import json
import requests
import hmac
import hashlib
import serialization.serializer as ser

DEFAULT_ROOT_CERT_PATH = "certs/device_aws_root_cert.pem"

def generate_csr(device: Device, private_key):
    csr = (
        x509.CertificateSigningRequestBuilder()
            .subject_name(x509.Name([
                x509.NameAttribute(NameOID.COMMON_NAME, device.device_name),
            ]))
            .sign(private_key, hashes.SHA256()
        )
    )

    csr_pem = csr.public_bytes(serialization.Encoding.PEM).decode()

    timestamp = get_time()
    plaintext = f"{device.device_name}:{timestamp}:{csr_pem}".encode()
    valid_hmac = hmac.new(str(device.serial_number).encode(), plaintext, hashlib.sha512).hexdigest()

    return {
            "device_name": device.device_name,
            "timestamp": timestamp,
            "csr": csr_pem,
            "hmac": valid_hmac
    }

def register_device(device: Device, private_key):
    #TODO make CA_URL configurable
    # Certificate Authority URL
    CA_URL = "https://registration-api-mtls.trailcount.io"
    csr = generate_csr(device, private_key)

    response = requests.post(
        f"{CA_URL}/register_device",
        json=csr,
        verify=DEFAULT_ROOT_CERT_PATH
    )

    return response

def renew_device(device: Device):
    CA_URL = "https://device-api-mtls.trailcount.io"
    
    response = requests.post(
        f"{CA_URL}/renew",
        json = {
            "device_name": device.device_name
        },
        verify = DEFAULT_ROOT_CERT_PATH,
        cert = device.cert_path
    )

    return response

def upload_trail_data(device: Device, trail_data):
    CA_URL = "https://device-api-mtls.trailcount.io"
    
    upload_request = {
        "name": device.device_name,
        "battery": trail_data["battery"],
        "data": trail_data["data"],
        "firmware_version": trail_data["firmware_version"],
        "rssi": trail_data["rssi"],
        "rsrp": trail_data["rsrp"],
        "rsrq": trail_data["rsrq"]
    }

    print(upload_request)

    response = requests.put(
        f"{CA_URL}/devices",
        json = upload_request,
        verify = DEFAULT_ROOT_CERT_PATH,
        cert = device.cert_path
    )
    print(response)
    print(response.status_code)
    print(response.headers)
    try:
        print(response.json())
    except ValueError as e:
        print(e)

# temp, remove later
if __name__=="__main__":
    device = Device(987654321, "mtls-device0001", "certs/mtls-device0001.pem")
    # response = renew_device(device)
    # print(response)
    # print(response.status_code)
    # print(response.headers)
    # print(response.json())

    timestamp = get_time()
    count = [{"timestamp": (timestamp-100), "count": 50}, {"timestamp": (timestamp-50), "count": 23}]
    trail_data = {
        "timestamp": timestamp,
        "battery": 99,
        "firmware_version": "1.0.0",
        "rssi": -61,
        "rsrp": -97,
        "rsrq": -7,
        "data": [
            {"timestamp": get_time(), "count": 184}
            ],
    }
    upload_trail_data(device, trail_data)

    # private_key = ec.generate_private_key(ec.SECP256R1())
    # response = register_device(device, private_key)

    # print(response)
    # print(response.status_code)
    # print(response.headers)
    # print(response.json())

    # if response.ok:
    #     cert_file_path = f"certs/{device.device_name}.pem"
    #     ser.serialize_cert(response.json()["certificate"], cert_file_path)
    #     key_dump = private_key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    #     ser.serialize_private_key(cert_file_path, key_dump)