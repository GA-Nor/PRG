"""Sample solution for Task 4: append to and extract a ZIP file."""

import os
import zipfile

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
notes_path = os.path.join(output_folder, "task4_notes.txt")
archive_path = os.path.join(output_folder, "task4_archive.zip")
extract_folder = os.path.join(output_folder, "task4_extracted")

os.makedirs(output_folder, exist_ok=True)

with open(notes_path, "w", encoding="utf-8") as notes:
    notes.write("These files are for ZIP practice.\n")

with zipfile.ZipFile(archive_path, "w") as archive:
    archive.write(input_path, "seek_practice.txt")

with zipfile.ZipFile(archive_path, "a") as archive:
    archive.write(notes_path, "task4_notes.txt")

with zipfile.ZipFile(archive_path, "r") as archive:
    for name in archive.namelist():
        info = archive.getinfo(name)
        print("File:", name)
        print("Size in bytes:", info.file_size)
        print("Compressed size in bytes:", info.compress_size)

    archive.extractall(extract_folder)

print(f"Extracted files to: {extract_folder}")
