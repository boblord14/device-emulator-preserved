import csv
from device import Device

def header_is_valid(device_file_path: str = "device.csv") -> bool:
    expected_fieldnames = ["serial_number", "device_name", "cert_path"]
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        fieldnames = file_reader.fieldnames
    return expected_fieldnames == fieldnames

def _deserialize_row(row) -> Device:
    """
    Creates a device from a single row of a dictionary containing device information.

    Parameters:
        row: A row of a dictionary, contains a serial number, a device name, and a path to a certification file.
    
    Return:
        Device: A device object corresponding to the input data.
    """
    # serial number could not be converted to an integer
    if not row["serial_number"].isdigit():
        return None

    serial_number = int(row["serial_number"])
    device_name = row["device_name"]
    cert_path = row["cert_path"]

    device = Device(serial_number, device_name, cert_path)

    return device

def deserialize_device(device_name: str, device_file_path : str = "device.csv") -> Device:
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            if row["device_name"] == device_name:
                device = _deserialize_row(row)
                return device

def deserialize_device_names(device_file_path : str = "device.csv"):
    device_names = []
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            device_names.append(row["device_name"])
    
    return device_names