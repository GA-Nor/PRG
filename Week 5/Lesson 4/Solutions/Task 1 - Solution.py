import csv
import json
from pathlib import Path


# The solution is in Solutions, so its parent folder is Lesson 4.
lesson_folder = Path(__file__).resolve().parent.parent
data_folder = lesson_folder / "Data"

with (data_folder / "oid_mapping.json").open(encoding="utf-8") as file:
    oid_mapping = json.load(file)

# Look up the OID instead of hard-coding it.
cpu_oid = None
for oid, details in oid_mapping.items():
    if details["field"] == "cpu_pct":
        cpu_oid = oid
        break

if cpu_oid is None:
    raise ValueError("CPU utilisation OID not found in the mapping.")

with (data_folder / "devices.json").open(encoding="utf-8") as file:
    devices = json.load(file)

device_names = {}
for device in devices:
    # CSV device IDs are text, so use text keys for the lookup.
    device_id = str(device["device_id"])
    device_names[device_id] = device["hostname"]

matching_measurements = 0
report_path = lesson_folder / "high_cpu.csv"

with (data_folder / "measurements.csv").open(encoding="utf-8", newline="") as input_file:
    measurements = csv.DictReader(input_file)

    # Write a fresh report each time the program runs.
    with report_path.open("w", encoding="utf-8", newline="") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(["timestamp", "device_id", "hostname", "cpu_pct"])

        for measurement in measurements:
            if measurement["oid"] != cpu_oid:
                continue

            value = measurement["value"].strip()
            if value == "":
                continue

            cpu_usage = float(value)
            if cpu_usage >= 90:
                timestamp = measurement["timestamp"]
                device_id = measurement["device_id"]

                if device_id in device_names:
                    hostname = device_names[device_id]
                else:
                    hostname = "Unknown device"

                print(f"{timestamp} | Device {device_id} ({hostname}) | CPU: {cpu_usage:.1f}%")
                writer.writerow([timestamp, device_id, hostname, value])
                matching_measurements += 1

print(f"Total matching measurements: {matching_measurements}")
