"""
TASK 3: COUNT ENTRIES BY VENDOR AND PRODUCT

Continue from Tasks 1 and 2. Read Data/vulnerability_sample.csv and write
Output/vendor_product_summary.txt.

Do not use the csv module. The sample fields do not contain commas.

Requirements:
1. Use a function to read the CSV header and rows into lists.
2. Count the rows for each vendorProject. In each row, vendorProject is
   at index 1.
3. Count the rows for each product. In each row, product is at index 2.
4. Use dictionaries to store the counts.
5. Use a function to write the total and both sets of counts to a text file.
6. Create the Output folder if it does not exist.

EXPECTED vendor_product_summary.txt
Vulnerability Entry Counts
Total entries: 500

Entries by vendorProject:
Northwind: 85
Contoso: 84
Fabrikam: 84
AdventureWorks: 83
Tailspin: 82
Woodgrove: 82

Entries by product:
Secure Portal: 84
Endpoint Manager: 84
File Server: 84
Mail Gateway: 84
Identity Service: 82
Cloud Console: 82
"""

import os

lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
output_folder = os.path.join(lesson_folder, "Output")
csv_path = os.path.join(data_folder, "vulnerability_sample.csv")
summary_path = os.path.join(output_folder, "vendor_product_summary.txt")


def read_csv_file(path):
    # TODO: Return the header list and a list of data-row lists.
    pass


def count_by_column(rows, column_index):
    # TODO: Return a dictionary containing each value and its count.
    pass


def write_summary(path, total_entries, vendor_counts, product_counts):
    # TODO: Write the total and both sets of counts to the summary.
    pass


if not os.path.isfile(csv_path):
    print("CSV file not found")
    exit(1)

header, entries = read_csv_file(csv_path)
vendor_counts = count_by_column(entries, 1)
product_counts = count_by_column(entries, 2)

if not os.path.exists(output_folder):
    os.mkdir(output_folder)

write_summary(summary_path, len(entries), vendor_counts, product_counts)
print(f"Summary created: {summary_path}")
