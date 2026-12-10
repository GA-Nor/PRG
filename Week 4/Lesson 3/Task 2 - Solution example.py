"""Sample solution for Task 2: overwrite every matching word."""

import os
import shutil

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
output_path = os.path.join(output_folder, "task2_practice_copy.txt")

os.makedirs(output_folder, exist_ok=True)
shutil.copyfile(input_path, output_path)

with open(output_path, "r+", encoding="utf-8") as file:
    text = file.read()
    count = text.count("error")
    start = 0

    for i in range(count):
        index = text.find("error", start)
        file.seek(0)
        file.read(index)
        position = file.tell()

        file.seek(position)
        file.write("issue")

        start = index + len("error")

    if count == 0:
        print("No matches found.")
    else:
        print(f"Replacements: {count}")

print(f"Practice copy: {output_path}")
