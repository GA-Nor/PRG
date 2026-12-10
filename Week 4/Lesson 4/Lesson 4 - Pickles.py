"""
SAVING PYTHON DATA WITH PICKLE

JSON, CSV, Text files are fine when storing basic data types:
- numbers, text, etc

However, when you want to save Python objects,
such as lists, dicts, classes etc.. we need serialization.

Pickle saves Python objects in a binary file and can load them again later.
However, only load pickle files you trust: loading a malicious pickle can run code.
"""

import os
import pickle

lesson_folder = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(lesson_folder, "Output")
pickle_path = os.path.join(output_folder, "students.pkl")

#List of dicts, complex object
students = [
    {"name": "Ana", "score": 85},
    {"name": "Bo", "score": 92},
    {"name": "Kim", "score": 78},
]

print(students)
# "wb" writes binary data and overwrites the file if it already exists.
with open(pickle_path, "wb") as file:
    pickle.dump(students, file)

print(f"Saved students to: {pickle_path}")

# "rb" reads binary data.
with open(pickle_path, "rb") as file:
    loaded_students = pickle.load(file)

print("The loaded data is of type: ",type(loaded_students))
print(loaded_students)
for student in loaded_students:
    print(f"{student['name']}: {student['score']}")
