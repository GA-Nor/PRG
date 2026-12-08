"""Sample solution for the username password cracking task."""

import os
import hashlib

lesson_folder = os.path.dirname(os.path.abspath(__file__))
passwords_path = os.path.join(lesson_folder, "Data", "passwords.txt")
csv_path = os.path.join(lesson_folder, "Data", "user_hashes.csv")

if not os.path.isfile(passwords_path) or not os.path.isfile(csv_path):
    print("Input file not found")
else:

    hash_to_password = {}

    with open(passwords_path, "r", encoding="utf-8") as passwords_file:
        for line in passwords_file:
            password = line.strip()
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            hash_to_password[password_hash] = password

    with open(csv_path, "r", encoding="utf-8") as csv_file:
        csv_file.readline()  # skip the header row
        for line in csv_file:
            username, password_hash = line.strip().split(",")
            if password_hash in hash_to_password:
                password = hash_to_password[password_hash]
                print(f"Username: {username} | Password: {password}")
