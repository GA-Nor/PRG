"""
TASK 2 - USERNAME PASSWORD CRACKING

Write a program that reads the list of plaintext passwords from
Data/passwords.txt (the same file used in Lesson 2) and the file
Data/user_hashes.csv, then prints every username whose password hash was
cracked, together with the matching plaintext password.
Write your solution in a separate Python file in this lesson folder.
You do not need to use functions. Do not change passwords.txt or
user_hashes.csv.

The CSV file has a header row, followed by one entry per line:
    Username,Password Hash

Each password hash in the CSV is a SHA256 hash of someone's password. Some
hashes in the CSV match a password from Data/passwords.txt; others don't
match any password in the list.

STEPS
1. Check whether Data/passwords.txt and Data/user_hashes.csv both exist. If
   either file is missing, print "Input file not found" and stop.
2. Open Data/passwords.txt for reading with UTF-8 encoding. Read each line,
   strip the newline, and hash the password with hashlib.sha256() to build
   a lookup that maps each password hash to its original plaintext
   password.
3. Open Data/user_hashes.csv for reading with UTF-8 encoding. Skip the
   header line, then read each remaining line, strip the newline and split
   it on a comma to get the username and password hash.
4. For every username whose password hash is found in your lookup from
   step 2, print:

   Username: {username} | Password: {password}

5. Usernames whose hash is not found in passwords.txt should be skipped;
   do not print anything for them.

HINTS
- Use os.path.dirname(os.path.abspath(__file__)) to find the script's
  folder, even when the working directory is somewhere else.
- Use os.path.join() to build the input paths, e.g.
  os.path.join(lesson_folder, "Data", "passwords.txt").
- Use os.path.isfile() to check that both input files exist before
  reading them.
- hashlib.sha256(password.encode()).hexdigest() turns a plaintext password
  into the same kind of hash string stored in the CSV.
- A dictionary is a convenient lookup: hash_to_password[password_hash] =
  password.
- file.readline() can be used once to read and discard the header line
  before looping over the rest of the file.
- line.strip().split(",") returns the username and hash in order.
"""
import os
import hashlib
#Your code starts here

""" Hints for creating paths and checking files
# You can get the current path string to this file using:
#   os.path.dirname(os.path.abspath(__file__))
# You can create path strings for the input files using:
#   os.path.join(lesson_folder, "Data", "passwords.txt")
#   os.path.join(lesson_folder, "Data", "user_hashes.csv")
# Use os.path.isfile(path) to check that both files exist before reading.
"""

""" Hints for building the password hash lookup
# Create an empty dictionary before the loop, e.g. hash_to_password = {}
# Read passwords.txt line by line, stripping each line to remove the newline
# Hash each password with hashlib.sha256(password.encode()).hexdigest()
# Store it in the dictionary as hash_to_password[password_hash] = password
"""

""" Hints for reading the CSV and printing matches
# Open user_hashes.csv and skip the header line first.
# Read each remaining line, strip it, and split it on "," to get the
#   username and password hash.
# Check whether the password hash exists in hash_to_password.
# If it does, print: f"Username: {username} | Password: {password}"
"""
