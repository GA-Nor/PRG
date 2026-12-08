"""
USER LOGIN REPORT
 
Write a program that reads users.csv from the provided DATA folder and
writes a sentence for each user to Output/login_report.txt.
Write your solution in a separate Python file in this lesson folder.
You do not need to use functions. Do not change users.csv.
 
The CSV file has no header. Each line contains:
    username,firstname,lastname,last_login
 
Each field in this exercise is plain text without commas, quotes or line
breaks. Do not use the csv module.
 
STEPS
1. Check whether DATA/users.csv exists. If it does not, print
   "CSV file not found" and stop without changing the report.
"""
import os
if not os.path.exists(DATA/users.csv):
    print( "CSV file not found")
    exit
 
"""
 
2. Open the CSV file for reading with UTF-8 encoding.
"""
with open("DATA/users.csv", "r", encoding="utf-8") as file:
 
"""
   3. Read each line, strip the newline and split it on commas to get the
   username, first name, last name and last login.
 
"""
for line in file:
    line = line.strip()
    username, firstname, lastname, last_login = line.split(",")
 
 
"""
4. Check whether the Output folder exists in this lesson folder. Create it
   only if it does not exist; otherwise, use the existing folder.
"""
if not os.path.exists("Output"):
    os.mkdir(Output)
 
""""
5. Open Output/login_report.txt using mode "w" and UTF-8 encoding. This creates
   the file if needed and overwrites it if it already exists.
"""
with open("Output/login_report.txt", "w", encoding="utf-8") as report:
 