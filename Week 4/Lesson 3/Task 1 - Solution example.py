"""Sample solution for Task 1: read and revisit file positions."""

import os

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")

with open(input_path, "r", encoding="utf-8") as file:
    print("Starting position:", file.tell())
    print("First line:", file.readline().strip())

    second_line_position = file.tell()
    print("Position after the first line:", second_line_position)
    print("Second line:", file.readline().strip())

    file.seek(second_line_position)
    print("Second line again:", file.readline().strip())

    file.seek(0)
    print("First line again:", file.readline().strip())
