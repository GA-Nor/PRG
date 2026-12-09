"""
TASK 4: APPEND TO AND EXTRACT A ZIP FILE (MEDIUM)

Create your own archive using Data/seek_practice.txt and a short notes file.
Do not change the original practice file.

1. Create the Output folder if needed.
2. Write a short message to Output/task4_notes.txt.
3. Create Output/task4_archive.zip in mode "w" and add the practice file as
   "seek_practice.txt".
4. Open the archive in mode "a" and add the notes file as "task4_notes.txt".
5. Open the archive in mode "r". Print each file name, its uncompressed size
   and its compressed size using namelist() and getinfo().
6. Extract both files to Output/task4_extracted.

The ZIP should contain exactly seek_practice.txt and task4_notes.txt, and
the extracted files should match their originals. Use only the archive you
created for extraction. Running again overwrites the notes, ZIP and extracted
files with these names; creating the ZIP with "w" prevents duplicate entries.
"""

import os
import zipfile

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
notes_path = os.path.join(output_folder, "task4_notes.txt")
archive_path = os.path.join(output_folder, "task4_archive.zip")
extract_folder = os.path.join(output_folder, "task4_extracted")

# Write your code here.
