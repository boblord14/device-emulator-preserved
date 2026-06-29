import csv
from device import Device

def _deserialize_row(row) -> Device:
    """
    Creates a device from a single row of a dictionary containing device information.

    Parameters:
        row: A row of a dictionary, contains a serial number, a device id, and a path to a root certification.
    
    Return:
        Device: A device object corresponding to the input data.
    """
    # serial number could not be converted to an integer
    if not row["serial_number"].isdigit():
        return None

    serial_number = int(row["serial_number"])
    device_id = row["device_id"]
    root_cert_path = row["root_cert_path"]

    device = Device(serial_number, device_id, root_cert_path)

    return device

def deserialize_device(device_id: str, device_file_path : str = "device.csv") -> Device:
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            if row["device_id"] == device_id:
                device = _deserialize_row(row)
                return device

def deserialize_device_names(device_file_path : str = "device.csv"):
    device_ids = []
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            device_ids.append(row["device_id"])
    
    return device_ids