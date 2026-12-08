"""
VULNERABILITY CSV REPORT USING FUNCTIONS

Read Data/vulnerability_sample.csv and produce the same two output files as
the lesson example:
    Output/vulnerability_report.txt
    Output/vulnerability_copy.csv

Do not use the csv module. The sample fields do not contain commas.

Write these functions:
1. read_csv_file(path) reads the header and data rows using split(",").
   Return the header and the list of rows.
2. write_report(path, rows) writes the text report shown below.
3. write_csv_file(path, header, rows) writes the header and rows as CSV text.

Create the Output folder if it does not exist. Keep the main program below
the functions: check that the input file exists, call the read function, then
call both write functions.

EXPECTED OUTPUT
The report begins with:

Vulnerability Records - Summary
Total entries: 500

Catalog entries:

It then lists all 500 data rows in the same order as the input file.
The CSV copy begins with this header and includes all 500 data rows:

cveID,vendorProject,product,dateAdded,forensicTriage
"""

import os

lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
output_folder = os.path.join(lesson_folder, "Output")
csv_path = os.path.join(data_folder, "vulnerability_sample.csv")
report_path = os.path.join(output_folder, "vulnerability_report.txt")
csv_output_path = os.path.join(output_folder, "vulnerability_copy.csv")


def read_csv_file(path):
    # TODO: Read the header and rows, then return both.
    pass


def write_report(path, rows):
    # TODO: Write the summary and each row to the text report.
    pass


def write_csv_file(path, header, rows):
    # TODO: Write the header and rows using join(",").
    pass


if not os.path.isfile(csv_path):
    print("CSV file not found")
    raise SystemExit(1)

header, entries = read_csv_file(csv_path)

if not os.path.exists(output_folder):
    os.mkdir(output_folder)

write_report(report_path, entries)
write_csv_file(csv_output_path, header, entries)
print(f"Report created: {report_path}")
