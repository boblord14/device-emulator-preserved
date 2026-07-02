import csv
# serialization will use CSVs for now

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