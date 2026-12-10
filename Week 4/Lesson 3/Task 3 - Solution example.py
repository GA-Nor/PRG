"""Sample solution for Task 3: create and inspect a ZIP file."""

import os
import zipfile

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
archive_path = os.path.join(output_folder, "task3_practice.zip")

os.makedirs(output_folder, exist_ok=True)

with zipfile.ZipFile(archive_path, "w") as archive:
    archive.write(input_path, "seek_practice.txt")

with zipfile.ZipFile(archive_path, "r") as archive:
    for name in archive.namelist():
        print("File:", name)
        info = archive.getinfo(name)
        print("Size in bytes:", info.file_size)
