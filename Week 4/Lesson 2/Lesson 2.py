"""
WEEK 4 - LESSON 2: PROCESSING CSV DATA

Lesson 1 wrote comma-separated data without the csv module. Here, split each
line into fields and process the records. This simple sample has no commas
inside field values. The fictional vulnerability records are for practice.
"""

import os


#Store the paths
lesson_folder = os.path.dirname(os.path.abspath(__file__))
print("File path: ", os.path.abspath(__file__))
print("Folder path: ",lesson_folder)
data_folder = os.path.join(lesson_folder, "Data")

csv_path = os.path.join(data_folder, "vulnerability_sample.csv")
output_folder = os.path.join(lesson_folder, "Output")
report_path = os.path.join(output_folder, "vulnerability_report.txt")






#Check if the path to the file we are reading exists
if not os.path.exists(csv_path):
    print("CSV file not found")
    exit(1)

#Prepare the list
entries = []

#Open the file
with open(csv_path, "r", encoding="utf-8") as data_file:
    #Read the header, and split it on , into a list
    #Readline reads a single line from the file, and the "cursor" moves to the next line. 
    #This way, the for loop wont read the header, itll start on line 2, not line 1
    header = data_file.readline().strip().split(",")
    #header = ["cveID","vendorProject","product","dateAdded","forensicTriage"]
    
    
    #for ever line, split and strip the string, and assign the correct element to a variable
    for line in data_file:
        row = line.strip().split(",")
        #row = ["CVE-2099-0001" , "Northwind" , "Secure Portal" , "2026-01-03" , "Yes"]
        cve_id = row[0]
        vendor = row[1]
        product = row[2]
        date_added = row[3]
        forensic_triage = row[4]

        entries.append((cve_id, vendor, product, date_added, forensic_triage))
        


#Write the text file, with summary
with open(report_path, "w", encoding="utf-8") as report:
    report.write("Vulnerability Records - Summary\n")
    report.write(f"Total entries: {len(entries)}\n\n")
    report.write("Catalog entries:\n")
    
    
    for cve_id, vendor, product, date_added, forensic_triage in entries:
        #(cve_id, vendor, product, date_added, forensic_triage)
        report.write(f"{cve_id} | {vendor} | {product} | Added: {date_added} | Forensic triage: {forensic_triage}\n"
        )

#Write the CSV file
csv_output_path = os.path.join(output_folder, "vulnerability_copy.csv")
with open(csv_output_path, "w", encoding="utf-8") as csv_file:
        csv_file.write(",".join(header) + "\n")
        for row in entries:
            csv_file.write(",".join(row) + "\n")

print(f"Report created: {report_path}")


"""
"""