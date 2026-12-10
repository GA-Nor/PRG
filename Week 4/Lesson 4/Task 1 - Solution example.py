"""Sample solution for Task 1: save a pickle and its SHA-256 hash."""

import hashlib
import os
import pickle

lesson_folder = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(lesson_folder, "Output")
pickle_path = os.path.join(output_folder, "students_checked.pkl")
info_path = os.path.join(output_folder, "students_checked_info.txt")

students = [
    {"name": "Ana", "score": 85},
    {"name": "Bo", "score": 92},
    {"name": "Kim", "score": 78},
]

os.makedirs(output_folder, exist_ok=True)

with open(pickle_path, "wb") as file:
    pickle.dump(students, file)

with open(pickle_path, "rb") as file:
    pickle_bytes = file.read()

file_hash = hashlib.sha256(pickle_bytes).hexdigest()
with open(info_path, "w", encoding="utf-8") as file:
    file.write(file_hash + "\n")

print("Pickle and information files saved.")
