"""Sample solution for the user login report task."""

import os

lesson_folder = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(lesson_folder, "DATA", "users.csv")
output_folder = os.path.join(lesson_folder, "Output")
report_path = os.path.join(output_folder, "login_report.txt")

if not os.path.isfile(csv_path):
    print("CSV file not found")
else:
    
    sentences = []
    
    with open(csv_path, "r", encoding="utf-8") as csv_file:
        for line in csv_file:
            username, firstname, lastname, last_login = line.strip().split(",")
            sentence = (f"The user {firstname} {lastname} with the username {username} last logged in {last_login}\n")
            sentences.append(sentence)
    
    if not os.path.exists(output_folder):
        os.mkdir(output_folder)
    with open(report_path, "w", encoding="utf-8") as report:
        for sentence in sentences:
            report.write(sentence)
    print("Report created")
    
