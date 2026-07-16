import csv
# serialization will use CSVs for now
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

#two approaches, serialize as seperate files or save everything to one file
def serialize_device(serial_number : int, device_name : str, cert_path : str, device_file_path : str = "device.csv") -> bool:
    """
    Saves the device's information at the specified device CSV file.

    Args:
        serial_number (int): The device's serial number.
        device_name (str): The device's name.
        cert_path (str): The path to the device's associated root certificate.
        device_file_path (str): The path to the device CSV file, "device.csv" by default.
    
    Returns:
        bool: True if the write was successful.
    """
    device_data = {"serial_number": serial_number, "device_name": device_name, "cert_path": cert_path}

    with open(device_file_path, "a", newline="") as file:
        fieldnames = ["serial_number", "device_name", "cert_path"]

        file_writer = csv.DictWriter(file, fieldnames=fieldnames)
        if _is_file_empty(device_file_path):
            file_writer.writeheader()
        file_writer.writerow(device_data)
    
    return True

def serialize_cert(cert, cert_file_path: str):
    with open(cert_file_path, "w") as file:
        file.write(cert)
    
    return True

def update_device_cert(device_name: str, cert_file_path: str, device_file_path : str = "device.csv"):
    device_found = False
    with open(device_file_path) as file, NamedTemporaryFile("w", delete_on_close=False, newline="") as tempfile:
        fieldnames = ["serial_number", "device_name", "cert_path"]

        file_reader = csv.DictReader(file)
        file_writer = csv.DictWriter(tempfile, fieldnames=fieldnames)

        file_writer.writeheader()
        for row in file_reader:
            if row["device_name"] == device_name:
                row["cert_path"] = cert_file_path
                device_found = True
            
            device_data = {"serial_number": row["serial_number"], "device_name": row["device_name"], "cert_path": row["cert_path"]}
            file_writer.writerow(device_data)
        tempfile.close()
        copyfile(tempfile.name, device_file_path)
    
    if not device_found:
        FileNotFoundError(f"Could not find device named \'{device_name}\' in device file \'{device_file_path}\'")

def serialize_private_key(cert_file_path: str, private_key):
    with open(cert_file_path, "ab") as file:
        file.write(private_key)