"""
FILE POSITIONS AND OVERWRITING TEXT

This example finds and overwrites the first "error" using seek() and tell().
It works on a copy, so the original practice file stays unchanged.
"""

import os
import shutil

lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")

input_path = os.path.join(data_folder, "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
output_path = os.path.join(output_folder, "seek_practice_copy.txt")


# Create or overwrite the practice copy before opening it with "r+"
# This way, we can keep testing without changing the original
shutil.copyfile(input_path, output_path)

# "r+" opens an existing file for both reading and writing.
with open(output_path, "r+") as file:
    # .tell() returns the current position of the "cursor" in the file
    print("Starting position:", file.tell())

    # Read the whole file into a string
    text = file.read()
    print("Position after reading:", file.tell())
    
    # Find the first "error" in the text, find() counts characters in the string, NOT Line endings (\n)
    index = text.find("error")
    print("Found at", index)
    
    # Since find returns -1 if not found, check that first
    if index == -1:
        print("The word 'error' was not found.")
    
    # Otherwise, go to that position
    else:
        #Go to the start
        file.seek(0)
        # Move to the start of "error"
        file.read(index)
        #.tell() returns the position in the file, including line endings
        position = file.tell()
        print("Position of the first 'error':", file.tell())

        # Both words are five bytes in UTF-8, so no following text is overwritten.
        # Go back to the start of "error"
        file.seek(position)
        # Overwrite with "issue"
        file.write("This was a mistake")
        # Check the change
        file.seek(position)
        print("Text at that position now:", file.read(30)) #read the 5 next characters

print(f"Practice copy: {output_path}")