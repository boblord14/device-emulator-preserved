import csv
from device import Device

def _deserialize_row(row) -> Device:
    # serial number could not be converted to an integer
    if not row["serial_number"].isdigit():
        return None

    serial_number = int(row["serial_number"])
    device_id = row["device_id"]
    trail_data_path = row["trail_data_path"]

    device = Device(serial_number, device_id, trail_data_path)

    return device

def deserialize_device(device_id: str, device_file_path : str = "device.csv") -> Device:
    with open(device_file_path) as csvfile:
        file_reader = csv.DictReader(device_file_path)
        for row in file_reader:
            if row["device_id"] == device_id:
                device = _deserialize_row(row)
                return device