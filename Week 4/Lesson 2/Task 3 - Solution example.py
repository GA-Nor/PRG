"""Sample solution for Task 3: count vulnerability entries by vendor and product."""

import os


def read_csv_file(path):
    entries = []

    with open(path, "r", encoding="utf-8") as data_file:
        header = data_file.readline().strip().split(",")

        for line in data_file:
            entries.append(line.strip().split(","))

    return header, entries


def count_by_column(rows, column_index):
    counts = {}

    for row in rows:
        value = row[column_index]
        counts[value] = counts.get(value, 0) + 1

    return counts


def write_summary(path, total_entries, vendor_counts, product_counts):
    with open(path, "w", encoding="utf-8") as summary:
        summary.write("Vulnerability Entry Counts\n")
        summary.write(f"Total entries: {total_entries}\n\n")

        summary.write("Entries by vendorProject:\n")
        for vendor, count in vendor_counts.items():
            summary.write(f"{vendor}: {count}\n")

        summary.write("\nEntries by product:\n")
        for product, count in product_counts.items():
            summary.write(f"{product}: {count}\n")


lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
output_folder = os.path.join(lesson_folder, "Output")
csv_path = os.path.join(data_folder, "vulnerability_sample.csv")
summary_path = os.path.join(output_folder, "vendor_product_summary.txt")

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
