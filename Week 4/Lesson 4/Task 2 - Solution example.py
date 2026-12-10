"""
Sample solution for Task 2: check and load a pickle.

Only load trusted pickle data. A plain hash does not prove that the data or
the accompanying text file came from a trusted source.
"""

import hashlib
import os
import pickle

lesson_folder = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(lesson_folder, "Output")
pickle_path = os.path.join(output_folder, "students_checked.pkl")
info_path = os.path.join(output_folder, "students_checked_info.txt")

if not os.path.isfile(pickle_path) or not os.path.isfile(info_path):
    print("Pickle file or information file not found. Run Task 1 first.")
    exit(1)

with open(info_path, "r", encoding="utf-8") as file:
    recorded_hash = file.read().strip()

with open(pickle_path, "rb") as file:
    pickle_bytes = file.read()

actual_hash = hashlib.sha256(pickle_bytes).hexdigest()

if recorded_hash != actual_hash:
    print("Hash does not match. Pickle was not loaded.")
    raise SystemExit(1)

loaded_students = pickle.loads(pickle_bytes)
print("Hash matches. Loaded data:")
for student in loaded_students:
    print(f"{student['name']}: {student['score']}")
