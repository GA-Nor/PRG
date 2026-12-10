"""
SAVE CLASS INSTANCES WITH PICKLE

1. Create a Student class with name and score attributes.
2. Create at least two Student instances and put them in a list.
3. Create the Output folder if needed.
4. Save the list to Output/student_objects.pkl using pickle.dump().
5. Open that file again and load the list with pickle.load().
6. Use a loop to print each loaded student's name and score.

Example output:
Ana: 85
Bo: 92

Hints:
- Define the Student class before creating or loading its instances.
- Use "wb" to write the pickle and "rb" to read it.
- Running the program again overwrites student_objects.pkl.

Only load trusted pickle files: a malicious pickle can run code.
"""

import os
import pickle

lesson_folder = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(lesson_folder, "Output")
pickle_path = os.path.join(output_folder, "student_objects.pkl")

# Write your code here.
