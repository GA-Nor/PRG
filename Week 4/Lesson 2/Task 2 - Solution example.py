"""Sample solution for Task 2: filter and summarize forensic triage records."""

import os


def read_csv_file(path):
    entries = []

    with open(path, "r", encoding="utf-8") as data_file:
        header = data_file.readline().strip().split(",")

        for line in data_file:
            entries.append(line.strip().split(","))

    return header, entries


def write_report(path, total_entries, yes_count, no_count, yes_entries):
    with open(path, "w", encoding="utf-8") as report:
        report.write("Forensic Triage Summary\n")
        report.write(f"Total entries: {total_entries}\n")
        report.write(f"Marked Yes: {yes_count}\n")
        report.write(f"Marked No: {no_count}\n\n")
        report.write("Entries marked Yes:\n")

        for row in yes_entries:
            report.write(
                f"{row[0]} | {row[1]} | {row[2]} | Added: {row[3]}\n"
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
report_path = os.path.join(output_folder, "triage_summary.txt")
filtered_csv_path = os.path.join(output_folder, "forensic_triage_yes.csv")

if not os.path.isfile(csv_path):
    print("CSV file not found")
    exit(1)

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
