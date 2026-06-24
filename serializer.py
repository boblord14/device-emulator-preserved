import csv
# serialization will use CSVs for now

def _is_file_empty(device_file_path):
    with open(device_file_path, "r") as file:
        first_char = file.read(1)
        
        file_empty = (first_char == "")

    return file_empty

#two approaches, serialize as seperate files or save everything to one file
def serialize_device(serial_number : int, device_id : str, root_cert_path : str, device_file_path : str = "device.csv") -> bool:
    device_data = {"serial_number": serial_number, "device_id": device_id, "root_cert_path": root_cert_path}

    with open(device_file_path, "a", newline="") as file:
        fieldnames = ["serial_number", "device_id", "root_cert_path"]

        file_writer = csv.DictWriter(file, fieldnames=fieldnames)
        if _is_file_empty(device_file_path):
            file_writer.writeheader()
        file_writer.writerow(device_data)
    
    return True