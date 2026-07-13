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

DEFAULT_ROOT_CERT_PATH = "certs/device_aws_root_cert.pem"

def generate_csr(device: Device):
    private_key = ec.generate_private_key(ec.SECP256R1()) # generate private key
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
        "body": json.dumps({
            "device_name": device.device_name,
            "timestamp": timestamp,
            "csr": csr_pem,
            "hmac": valid_hmac
        })
    }

def register_device(device: Device):
    #TODO make CA_URL configurable
    # Certificate Authority URL
    CA_URL = "https://j1zdd2h584.execute-api.us-east-1.amazonaws.com/tst_trailcount_device_registration_api_stage" #"registration-api-tst.trailcount.io"
    csr = generate_csr(device)

    response = requests.post(
        f"{CA_URL}/register_device",
        json=csr,
        verify=DEFAULT_ROOT_CERT_PATH
    )

    return response

def renew_device(device: Device):
    CA_URL = "https://j1zdd2h584.execute-api.us-east-1.amazonaws.com/tst_trailcount_device_registration_api_stage"
    
    response = requests.put(
        f"{CA_URL}/renew",
        json = {
            "body": json.dumps({"device_name": device.device_name})
        },
        verify = DEFAULT_ROOT_CERT_PATH,
        cert = device.cert_path
    )

    return response

def upload_trail_data(device: Device, traildata):
    CA_URL = "https://gd2hkr8hy9.execute-api.us-east-1.amazonaws.com/tst_trailcount_device_api_stage"
    
    upload_request = {
    "body": json.dumps({
        "device_name": device.device_name,
        "battery": traildata.battery,
        "data": [{traildata.timestamp_count}],
        "firmware_version": traildata.version
        })
    }

    response = requests.put(
        f"{CA_URL}/devices",
        json = upload_request,
        verify = DEFAULT_ROOT_CERT_PATH,
        cert = device.cert_path
    )

# temp, remove later
if __name__=="__main__":
    device = Device(3981528651, "3825498829", ".")
    response = register_device(device)
    
    print(response.status_code)
    print(response.json())