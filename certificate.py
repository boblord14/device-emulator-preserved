from time_retrieval import get_time
from device import Device
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography import x509
from cryptography.x509.oid import NameOID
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
    valid_hmac = hmac.new(device.serial_number.encode(), plaintext, hashlib.sha512).hexdigest()

    return {
            "device_name": device.device_name,
            "timestamp": timestamp,
            "csr": csr_pem,
            "hmac": valid_hmac
    }

def register_device(device: Device, private_key, expiration_date: str = None):
    #TODO make CA_URL configurable
    # Certificate Authority URL
    CA_URL = "https://registration-api-trailblazers.trailcount.io"
    csr = generate_csr(device, private_key)
    if expiration_date:
        csr["expiration"] = expiration_date

    response = requests.post(
        f"{CA_URL}/register_device",
        json=csr,
        verify=DEFAULT_ROOT_CERT_PATH
    )

    return response

def renew_device(device: Device, expiration_date=None):
    CA_URL = "https://device-api-trailblazers.trailcount.io"

    renew_request = {
            "device_name": device.device_name
    }
    
    if expiration_date:
        renew_request["expiration"] = expiration_date

    response = requests.post(
        f"{CA_URL}/renew",
        json = renew_request,
        verify = DEFAULT_ROOT_CERT_PATH,
        cert = (device.cert_path, device.pk_path)
    )

    return response

def upload_trail_data(device: Device, trail_data):
    CA_URL = "https://device-api-trailblazers.trailcount.io"
    
    upload_request = {
        "name": device.device_name,
        "battery": trail_data["battery"],
        "data": trail_data["data"],
        "firmware_version": trail_data["firmware_version"],
        "rssi": trail_data["rssi"],
        "rsrp": trail_data["rsrp"],
        "rsrq": trail_data["rsrq"]
    }


    response = requests.put(
        f"{CA_URL}/devices",
        json = upload_request,
        verify = DEFAULT_ROOT_CERT_PATH,
        cert = (device.cert_path, device.pk_path)
    )

    return response

def test_connectivity(device: Device, device_data):
    CA_URL = "https://device-api-trailblazers.trailcount.io"

    upload_request = {
        "name": device.device_name,
        "firmware_version": device_data["firmware_version"],
        "date_manufactured": device_data["date_manufactured"],
    }

    if "notes" in device_data:
        upload_request["notes"] = device_data["notes"]

    response = requests.post(
            f"{CA_URL}/devices",
            json = upload_request,
            verify = DEFAULT_ROOT_CERT_PATH,
            cert = (device.cert_path, device.pk_path)
    )

    return response