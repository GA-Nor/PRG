import os

lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
output_folder = os.path.join(lesson_folder, "Output")
csv_path = os.path.join(data_folder, "vulnerability_sample.csv")
report_path = os.path.join(output_folder, "triage_summary.txt")
csv_output_path = os.path.join(output_folder, "forensic_triage_yes.csv")

try:
    def read_csv_file(path):
        with open(path, "r", encoding="utf-8") as file:
            header = file.readline().strip().split(",")
            rows = []
            for line in file:
                row = line.strip().split(",")
                rows.append(row)
        return header, rows

    def write_report(path, rows):
        yes_rows = [row for row in rows if row[4] == "Yes"]
        forensicTriage_true = sum(row[4] == "Yes" for row in rows)
        forensicTriage_false = sum(row[4] == "No" for row in rows)
        forensicTriage_total = sum(row[4] in ("No", "Yes") for row in rows) # ("No", "Yes") is the same as Yes or No
        with open(path, "w", encoding="utf-8") as report:
            report.write(
                "Vulnerability Records - Summary\n"
                "Forensic Triage Summary\n"
                f"Total entries: {forensicTriage_total},\n"
                f"Marked Yes: {forensicTriage_true},\n"
                f"Marked No: {forensicTriage_false}\n\n"
                "Entries marked Yes:\n"
            )

            for cveID, vendorProject, product, dateAdded, forensicTriage in yes_rows:
                report.write(
                    f"{cveID} | {vendorProject} | {product} | Added: {dateAdded} "
                    f"| Forensic triage: {forensicTriage}\n"
                )
       

        return forensicTriage_true, forensicTriage_false

    def write_csv_file(path, header, rows):
        with open(path, "w", encoding="utf-8") as csv_file:
                csv_file.write(",".join(header) + "\n")
                for row in rows:
                    csv_file.write(",".join(row) + "\n")

    if not os.path.isfile(csv_path):
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    header, entries = read_csv_file(csv_path)

    if not os.path.exists(output_folder):
        os.mkdir(output_folder)

    write_report(report_path, entries)
    write_csv_file(csv_output_path, header, [row for row in entries if row[4] == "Yes"])
    print(f"Report created: {report_path}")

except OSError as error:
    print(f"OS error occurred: {error}")
