"""Sample solution for the vulnerability CSV report task."""

import os


def read_csv_file(path):
    entries = []

    with open(path, "r", encoding="utf-8") as data_file:
        header = data_file.readline().strip().split(",")

        for line in data_file:
            entries.append(line.strip().split(","))

    return header, entries


def write_report(path, rows):
    with open(path, "w", encoding="utf-8") as report:
        report.write("Vulnerability Records - Summary\n")
        report.write(f"Total entries: {len(rows)}\n\n")
        report.write("Catalog entries:\n")

        for row in rows:
            report.write(
                f"{row[0]} | {row[1]} | {row[2]} | Added: {row[3]} "
                f"| Forensic triage: {row[4]}\n"
            )


def write_csv_file(path, header, rows):
    with open(path, "w", encoding="utf-8") as csv_file:
        csv_file.write(",".join(header) + "\n")

        for row in rows:
            csv_file.write(",".join(row) + "\n")


lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
output_folder = os.path.join(lesson_folder, "Output")
csv_path = os.path.join(data_folder, "vulnerability_sample.csv")
report_path = os.path.join(output_folder, "vulnerability_report.txt")
csv_output_path = os.path.join(output_folder, "vulnerability_copy.csv")

if not os.path.isfile(csv_path):
    print("CSV file not found")
    exit(1)

header, entries = read_csv_file(csv_path)

if not os.path.exists(output_folder):
    os.mkdir(output_folder)

write_report(report_path, entries)
write_csv_file(csv_output_path, header, entries)
print(f"Report created: {report_path}")
