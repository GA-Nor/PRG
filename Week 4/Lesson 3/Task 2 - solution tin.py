"""
TASK 2: OVERWRITE MATCHING WORDS (MEDIUM)
 
Use Data/seek_practice.txt to practice finding and overwriting text.
 
1. Create the Output folder if needed and copy the practice file to
   Output/task2_practice_copy.txt. Do not change the original file.
2. Open the copy with "r+" and UTF-8 encoding.
3. Find each occurrence of "error" and overwrite it with "issue".
   Use seek() and tell() to reach each match in the file.
4. Print the number of replacements. The provided file has 3 matches.
5. If there are no matches, print that none were found.
 
Hints:
- Both words use five bytes in UTF-8, so the following text is not overwritten.
- A string index is not necessarily a file position. As in the lesson, seek
  to the start, read up to the index, then use tell() to save the position.
- str.find() accepts a second argument to begin searching after a match.
- The copy is recreated each time, so it is safe to run the solution again.
"""
 
import os
import shutil
 
lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
output_path = os.path.join(output_folder, "task2_practice_copy.txt")
 
# Write your code here.
 
os.makedirs(output_folder, exist_ok=True)
 
shutil.copy2(input_path, output_path)
 
 
with open(output_path, "r+") as file:
 
    clean_file = False
    change_counter = 0
 
    while not clean_file:
        file.seek(0)
        text = file.read()
        index = text.find("error")
 
        if index == -1:
            clean_file = True
 
        elif clean_file == False:
            file.seek(0)
            file.read(index)
            position = file.tell()
            file.seek(position)
            file.write("issue")
            change_counter += 1
 
    if change_counter >0:
        print(f"{change_counter} error's has been changed out with issue")
    else:
        print("No error found")