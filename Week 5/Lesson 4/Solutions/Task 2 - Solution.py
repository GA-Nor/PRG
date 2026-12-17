import csv
import json
from pathlib import Path


lesson_folder = Path(__file__).resolve().parent.parent
data_folder = lesson_folder / "Data"

with (data_folder / "oid_mapping.json").open(encoding="utf-8") as file:
    oid_mapping = json.load(file)

cpu_oid = None
for oid, details in oid_mapping.items():
    if details["field"] == "cpu_pct":
        cpu_oid = oid
        break

if cpu_oid is None:
    raise ValueError("CPU utilisation OID not found in the mapping.")

with (data_folder / "devices.json").open(encoding="utf-8") as file:
    devices = json.load(file)

# CSV device IDs are strings, so use strings as the dictionary keys.
devices_by_id = {}
for device in devices:
    devices_by_id[str(device["device_id"])] = device

highest_cpu = None
highest_device_ids = []

with (data_folder / "measurements.csv").open(encoding="utf-8", newline="") as file:
    measurements = csv.DictReader(file)

    for measurement in measurements:
        if measurement["oid"] != cpu_oid:
            continue

        value = measurement["value"].strip()
        if value == "":
            continue

        cpu_usage = float(value)
        device_id = measurement["device_id"]

        # A new maximum replaces the previous maximum and its devices.
        if highest_cpu is None or cpu_usage > highest_cpu:
            highest_cpu = cpu_usage
            highest_device_ids = [device_id]
        elif cpu_usage == highest_cpu and device_id not in highest_device_ids:
            highest_device_ids.append(device_id)

if highest_cpu is None:
    raise ValueError("No CPU measurements found.")

# Check all matching devices before creating the report.
for device_id in highest_device_ids:
    if device_id not in devices_by_id:
        raise ValueError(f"Device {device_id} not found in the inventory.")

report_path = lesson_folder / "high_cpu_report.csv"
with report_path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["hostname", "ip_address", "location", "cpu_pct"])

    for device_id in highest_device_ids:
        device = devices_by_id[device_id]
        writer.writerow([
            device["hostname"],
            device["ip_address"],
            device["location"],
            highest_cpu,
        ])

print(f"Highest CPU utilisation: {highest_cpu:g}%")
print(f"Report saved to {report_path}")
