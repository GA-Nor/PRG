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
2. Open the CSV file for reading with UTF-8 encoding.
3. Read each line, strip the newline and split it on commas to get the
   username, first name, last name and last login.
4. Check whether the Output folder exists in this lesson folder. Create it
   only if it does not exist; otherwise, use the existing folder.
5. Open Output/login_report.txt using mode "w" and UTF-8 encoding. This creates
   the file if needed and overwrites it if it already exists.
6. For each user, write the following sentence on its own line:

   The user {firstname} {lastname} with the username {username} last logged in {last_login}

7. Print "Report created" after the report is written. Print a helpful error
   if the input cannot be read, the folder cannot be created, or the output
   cannot be written.

EXPECTED Output/login_report.txt CONTENTS
The user Ana Berg with the username aberg last logged in 2026-12-01
The user Bo Sol with the username bsol last logged in 2026-12-03
The user Kim Nord with the username knord last logged in 2026-12-05


HINTS
- Use os.path.dirname(os.path.abspath(__file__)) to find the script's folder,
  even when the working directory is somewhere else.
- Use os.path.join() or pathlib.Path to build the input path.
- Use os.path.isfile() or Path.is_file() to check the CSV file.
- Use os.path.exists() or Path.exists() to check the Output folder, then
  os.mkdir() or Path.mkdir() to create it if needed.
- line.strip().split(",") returns the fields in their original order.
- An f-string can insert the values into each sentence.
"""
import os
#Your code starts here

""" Hints for creating paths and handling files
#Input:
# You can get the current path string to the this file using: os.path.dirname(os.path.abspath(__file__))
# You can create a path string for the CSV file using: os.path.join(lesson_folder, "DATA", "users.csv")
#Output
# When you have the lesson folder path, you can create the output folder path using: os.path.join(path1, folder name)
# You can create the report path using: os.path.join(output_folder, filename)
"""


""" Hint for checking if a file or folder exists
- Use os.path.isfile(path) to check if a file exists.
- Use os.path.exists(path) to check if a folder exists.
"""


""" Hints for reading and writing files
- with open(path, "r", encoding="utf-8") as file: to read a file.
- with open(path, "w", encoding="utf-8") as file: to write a file.

- Use line.strip().split(",") to get the fields from each line.
- Use f-strings to format the output sentences.
"""

""" Hints for processing CSV lines into sentences
# Read the CSV file using a for loop, reading each line
# the username, firstname, lastname and last_login = each line, but split by commas and stripped of whitespace if necessary
# Prepare each sentence string and store it in an empty list, we'll write to the file later
"""

""" Hints for creating the output folder and writing the report file
# Check if the output folder exists using os.path.exists() and create it if needed using os.mkdir()
# Create/write the report file
# write each element of the list to the report file, each on its own line. \n creates a new line.
"""