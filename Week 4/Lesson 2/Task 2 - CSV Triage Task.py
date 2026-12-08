"""
TASK 2: FILTER AND SUMMARIZE FORENSIC TRIAGE RECORDS

Continue from Task 1. Read Data/vulnerability_sample.csv and produce:
    Output/triage_summary.txt
    Output/forensic_triage_yes.csv

Do not use the csv module. The sample fields do not contain commas.

Requirements:
1. Reuse functions like the ones from Task 1 to read the CSV, write a text
   report, and write a CSV file.
2. Each data row is a list. row[4] contains the forensicTriage value.
3. Keep rows where row[4] is "Yes" in a new list.
4. Count how many rows are marked "Yes" and how many are marked "No".
5. Write the counts and only the "Yes" rows to triage_summary.txt.
6. Write the header and only the "Yes" rows to forensic_triage_yes.csv.
7. Create the Output folder if it does not exist.

EXPECTED OUTPUT
The report begins with:

Forensic Triage Summary
Total entries: 500
Marked Yes: 250
Marked No: 250

Entries marked Yes:
It then lists all 250 rows marked "Yes", in input order. The first entries are:

CVE-2099-0001 | Northwind | Secure Portal | Added: 2026-01-03
CVE-2099-0003 | Northwind | File Server | Added: 2026-01-08
CVE-2099-0005 | Northwind | Secure Portal | Added: 2026-01-11

The filtered CSV begins with this header and includes all 250 "Yes" rows:

cveID,vendorProject,product,dateAdded,forensicTriage
"""

import os

lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
output_folder = os.path.join(lesson_folder, "Output")
csv_path = os.path.join(data_folder, "vulnerability_sample.csv")
report_path = os.path.join(output_folder, "triage_summary.txt")
filtered_csv_path = os.path.join(output_folder, "forensic_triage_yes.csv")


def read_csv_file(path):
    # TODO: Return the header list and a list of data-row lists.
    pass


def write_report(path, total_entries, yes_count, no_count, yes_entries):
    # TODO: Write the counts and the "Yes" entries to the report.
    pass


def write_csv_file(path, header, rows):
    # TODO: Write the header and rows using join(",").
    pass


if not os.path.isfile(csv_path):
    print("CSV file not found")
    exit(0)

header, entries = read_csv_file(csv_path)

yes_entries = []
yes_count = 0
no_count = 0

for row in entries:
    if row[4] == "Yes":
        yes_entries.append(row)
        yes_count = yes_count + 1
    elif row[4] == "No":
        no_count = no_count + 1

if not os.path.exists(output_folder):
    os.mkdir(output_folder)

write_report(report_path, len(entries), yes_count, no_count, yes_entries)
write_csv_file(filtered_csv_path, header, yes_entries)
print(f"Report created: {report_path}")
