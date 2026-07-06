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

DEFAULT_ROOT_CERT_PATH = "certs/root_ca.cert"
#TODO make CA_URL configurable
# Certificate Authority URL
CA_URL = "registration-api-tst.trailcount.io"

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

    csr_pem = csr.public_bytes(serialization.Encoding.pem).decode()

    timestamp = get_time()
    plaintext = f"{device.device_name}:{timestamp}:{csr_pem}".encode()
    valid_hmac = hmac.new(device.serial_number.encode(), plaintext, hashlib.sha512).hexdigest()

    return {
        "body": json.dumps({
            "device_name": device.device_name,
            "timestamp": timestamp,
            "csr": csr_pem,
            "hmac": valid_hmac
        })
    }

def register_device(device: Device):
    csr = generate_csr(device)

    requests.post(
        f"{CA_URL}/register_device",
        json=csr,
        verify=DEFAULT_ROOT_CERT_PATH
    )

