"""
Data/devices.json - contains device info in the following format
[
    {
        "device_id": 1,
        "ip_address": "192.168.1.1",
        "hostname": "RTR-01",
        "device_type": "Router",
        "location": "Server room",
        "interfaces": 4
    },
    ......
]

Data/measurements.csv - contains readings for each device in the following format:
timestamp,device_id,oid,value,status


Data/oid_mapping.json - contains OID to name mapping, in the following format:
{
  "1.3.6.1.2.1.1.5.0": {
                        "name": "sysName",
                        "field": "hostname",
                        "source": "SNMPv2-MIB",
                        "syntax": "DisplayString",
                        "unit": "text",
                        "description": "Reported device name at poll time"
                        },
  "1.3.6.1.2.1.1.1.0": ......
}


"""

import csv
import json
from pathlib import Path

# prepare the path
data_folder = Path(__file__).resolve().parent / "Data"

# json.load converts the JSON object into a Python dictionary.
with (data_folder / "oid_mapping.json").open(encoding="utf-8") as file:
    oid_mapping = json.load(file)

# Each dictionary entry has an OID as its key and its details as its value.
# Start with None so we can detect whether a matching OID was found.
cpu_oid = None
for oid, details in oid_mapping.items():
    #What does .items look like?
    if details["field"] == "cpu_pct":
        cpu_oid = oid
        break  # Stop looking once we find the CPU OID.

# Stop with here an error if the mapping does not contain a CPU OID.
if cpu_oid is None:
    raise ValueError("CPU utilisation OID not found in the mapping.")

# The device JSON contains a list of dictionaries, one for each device.
with (data_folder / "devices.json").open(encoding="utf-8") as file:
    devices = json.load(file)


# Create a dictionary where a device ID can be used to find its hostname.
device_names = {}
for device in devices:
    # CSV values are strings, so convert the numeric JSON device ID to a string.
    device_id = str(device["device_id"])
    # Use hostname as value.
    device_names[device_id] = device["hostname"]
    print("Added device:", device_id)

# Show the first device ID as an example of a dictionary key.
for d, v in device_names.items():
    print("D in device_names:", d, "V:", v)
    break

# Count individual measurements that meet the threshold
matching_measurements = 0

# DictReader turns each CSV row into a dictionary using the column names.
with (data_folder / "measurements.csv").open(encoding="utf-8", newline="") as file:
    measurements = csv.DictReader(file)

    for measurement in measurements:
        # Skip measurements for metrics other than CPU utilisation.
        if measurement["oid"] != cpu_oid:
            #Skip the rest of the code for this iteration if the oid is not the cpu_oid we found earlier
            continue

        # Blank values mean there was no reading; they are not zero.
        value = measurement["value"].strip()
        if value == "":
            #Skip the rest of the code for this iteration if value is blank
            continue

        # CSV values are text, so convert the reading to a number to compare it.
        cpu_usage = float(value)
        if cpu_usage >= 90:
            timestamp = measurement["timestamp"]
            device_id = measurement["device_id"]

            # If the device is known, get its hostname.
            if device_id in device_names:
                hostname = device_names[device_id]
            else:
                hostname = "Unknown device"

            # :1f displays a float with 1 decimal point
            print(f"{timestamp} | Device {device_id} ({hostname}) | CPU: {cpu_usage:.1f}%")
            matching_measurements += 1

print(f"Total matching measurements: {matching_measurements}")