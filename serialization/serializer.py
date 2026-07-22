import csv
from tempfile import NamedTemporaryFile
from shutil import copyfile

def _is_file_empty(device_file_path) -> bool:
    """
    Checks if the file at the given file_path is empty.

    Args:
        device_file_path (str): The path to the file that should be checked.
    
    Returns:
        bool: True if the file is empty, False otherwise.
    """
    with open(device_file_path, "r") as file:
        first_char = file.read(1)
        
        file_empty = (first_char == "")

    return file_empty

def serialize_device(serial_number : str, device_name : str, cert_path : str, pk_path : str, device_file_path : str = "device.csv") -> bool:
    """
    Saves the device's information at the specified device CSV file.

    Args:
        serial_number (str): The device's serial number.
        device_name (str): The device's name.
        cert_path (str): The path to the device's associated root certificate.
        pk_path (str): The path to the device's associated private key.
        device_file_path (str): The path to the device CSV file, "device.csv" by default.
    
    Returns:
        bool: True if the write was successful.
    """
    device_data = {"serial_number": serial_number, "device_name": device_name, "cert_path": cert_path, "pk_path": pk_path}

    with open(device_file_path, "a", newline="") as file:
        fieldnames = ["serial_number", "device_name", "cert_path", "pk_path"]

        file_writer = csv.DictWriter(file, fieldnames=fieldnames)
        if _is_file_empty(device_file_path):
            file_writer.writeheader()
        file_writer.writerow(device_data)
    
    return True

def serialize_cert(cert, cert_file_path: str):
    with open(cert_file_path, "w") as file:
        file.write(cert)
    
    return True

def _update_field(device_name : str, fieldname : str, value, device_file_path : str = "device.csv"):
    device_found = False
    with open(device_file_path) as file, NamedTemporaryFile("w", delete_on_close=False, newline="") as tempfile:
        fieldnames = ["serial_number", "device_name", "cert_path", "pk_path"]
        if not (fieldname in  fieldnames):
            raise KeyError(f"Given field, \'{fieldname}\', not in list of fields accepted for devices: {", ".join(fieldnames)}")

        file_reader = csv.DictReader(file)
        file_writer = csv.DictWriter(tempfile, fieldnames=fieldnames)

        file_writer.writeheader()
        for row in file_reader:
            if row["device_name"] == device_name:
                row[fieldname] = value
                device_found = True
            
            device_data = {
            "serial_number": row["serial_number"], "device_name": row["device_name"], "cert_path": row["cert_path"], "pk_path": row["pk_path"]
            }
            file_writer.writerow(device_data)
        tempfile.close()
        copyfile(tempfile.name, device_file_path)
    
    if not device_found:
        raise FileNotFoundError(f"Could not find device named \'{device_name}\' in device file \'{device_file_path}\'")

def update_device_cert(device_name: str, cert_file_path: str, device_file_path: str = "device.csv"):
    _update_field(device_name, fieldname="cert_path", value=cert_file_path, device_file_path=device_file_path)

def update_device_key(device_name: str, pk_file_path: str, device_file_path: str = "device.csv"):
    _update_field(device_name, fieldname="pk_path", value=pk_file_path, device_file_path=device_file_path)

def serialize_private_key(private_key, file_path: str) -> bool:
    with open(file_path, "wb") as file:
        file.write(private_key)
    
    return True