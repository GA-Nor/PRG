import os
import shutil

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
output_path = os.path.join(output_folder, "task2_practice_copy.txt")

os.makedirs(output_folder, exist_ok=True)
shutil.copyfile(input_path, output_path)

with open(output_path, "r+", encoding="UTF-8") as file:
    print(f"Starting pos: {file.tell()}")
    text = file.read()
    print(f"Pos after read {file.tell()}")
    replacements = text.count("error")
    updated_text = text.replace("error", "issue")
    file.seek(0)
    file.write(updated_text)

    if replacements:
        print(f"Number of replacements: {replacements}")
    else:
        print("No matches were found.")
