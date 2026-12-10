"""Sample solution for Task 3: pickle Student instances."""

import os
import pickle


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
    
    def get_info(self):
        return self.name, self.score


lesson_folder = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(lesson_folder, "Output")
pickle_path = os.path.join(output_folder, "student_objects.pkl")

students = [Student("Ana", 85), Student("Bo", 92)]

os.makedirs(output_folder, exist_ok=True)

with open(pickle_path, "wb") as file:
    pickle.dump(students, file)

# Only load pickle files from a trusted source.
with open(pickle_path, "rb") as file:
    loaded_students = pickle.load(file)

for student in loaded_students:
    print(student.get_info())
    #or
    print(f"{student.name}: {student.score}")
