import csv
from device import Device
from os.path import exists as file_exists

def header_is_valid(device_file_path: str = "device.csv") -> bool:
    """
    Compares the header in the given csv file against the ones expected for deserialization and returns if it is valid.

    Parameters:
        device_file_path: The path to the csv file to be checked.

    Return:
        bool: True if the header matches expectations, False otherwise.
    """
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
    """
    Deserializes the device with the given name at the given CSV file.

    Parameters:
        device_name: The name of the device that should be deserialized.
        device_file_path: The path to the CSV file the device should be deserialized from.
    
    Return:
        Device: A device object corresponding to the data for a device with the given name.
    """
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            if row["device_name"] == device_name:
                device = _deserialize_row(row)
                return device

def deserialize_device_names(device_file_path : str = "device.csv"):
    """
    Provides a list of all device names stored at the given CSV file.

    Parameters:
        device_file_path: The path of the CSV file to pull the names from.
    
    Return:
        str[]: An array of strings containing all the device names.
    """
    device_names = []
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            device_names.append(row["device_name"])
    
    return device_names

def serial_number_is_unique(serial_number, device_file_path : str = "device.csv") -> bool:
    """
    Checks the device file to see if the given serial number is not already used.

    Parameters:
        serial_number: The serial number being checked for uniqueness.
        device_file_path: The path of the device CSV file to pull the serial number from.

    Return:
        bool: Returns False if the serial number is being used by a device in the CSV file, True otherwise.
    """
    if not file_exists(device_file_path):
        return True
    
    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            if row["serial_number"] == serial_number:
                return False
        return True

def device_name_is_unique(device_name: str, device_file_path : str = "device.csv") -> bool:
    """
    Checks the device file to see if the given device name is not already used.

    Parameters:
        device_name: The name being checked for uniqueness.
        device_file_path: The path of the device CSV file to pull the device names from.

    Return:
        bool: Returns False if the device name was found in the CSV file, True otherwise.
    """
    if not file_exists(device_file_path):
        return True

    with open(device_file_path) as file:
        file_reader = csv.DictReader(file)
        for row in file_reader:
            if row["device_name"] == device_name:
                return False
        return True