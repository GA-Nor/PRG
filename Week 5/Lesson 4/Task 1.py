"""
TASK 1: High CPU Report

Repeat the SNMP data analysis from the demonstration using the files in the
Data folder.

- Find the CPU utilisation OID using the OID mapping.
- Read the measurements and find CPU readings of 90% or higher.
- Use the device inventory to find each device's hostname.
- Display the timestamp, device ID, hostname, and CPU utilisation for each
  matching reading, followed by the total number of matching readings.
- Write the matching readings to high_cpu.csv in the Lesson 4 folder. Include
  the columns timestamp, device_id, hostname, and cpu_pct.
- A blank reading is not a measurement and should not be included. If an ID
  is missing from the inventory, use "Unknown device" for its hostname.

Each run should replace the previous report. Include the column names even
when there are no matching readings.

(This code is largely based on the demonstration.)
YOUR CODE
"""
