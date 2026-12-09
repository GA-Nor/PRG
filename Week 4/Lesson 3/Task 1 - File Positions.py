"""
TASK 1: FILE POSITIONS (EASY)

Use Data/seek_practice.txt to practice tell() and seek().

1. Open the file for reading with UTF-8 encoding.
2. Print the starting position using tell().
3. Read and print the first line. Save the new position using tell().
4. Read and print the second line.
5. Use seek() with the saved position, then read and print the second line
   again. It should be the same as before.
6. Use seek(0) to return to the beginning and print the first line again.

Do not change the practice file.

The first line starts with "The blue team" and the second starts with
"They review". The position after the first line may vary with line endings.
"""

import os

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")

# Write your code here.
