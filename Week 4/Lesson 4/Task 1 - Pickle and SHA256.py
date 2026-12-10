"""
SAVE PICKLED DATA AND ITS HASH

Combine the pickle lesson with SHA-256 hashing. 

1. Pickle the data to Output/students_checked.pkl.
2. Read the pickle file as bytes and calculate its SHA-256 hash.
3. Write only the SHA-256 hash to Output/students_checked_info.txt.
4. Print a message saying the files were saved.

Create the Output folder if needed. Save the two files for Task 2. Running
this task again overwrites them.

Hints:
- pickle.dump(data, file) writes to a file opened in "wb" mode.
- file.read() on a file opened in "rb" mode returns bytes.
- hashlib.sha256(data_bytes).hexdigest() calculates the hash.
"""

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

# Write your code here.
