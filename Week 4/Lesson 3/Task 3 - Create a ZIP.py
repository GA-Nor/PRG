"""
TASK 3: CREATE A ZIP FILE (EASY)

Use the zipfile module to put Data/seek_practice.txt into a ZIP file.

1. Create the Output folder if it does not exist.
2. Create Output/task3_practice.zip with mode "w".
3. Add the practice file to the archive with the name "seek_practice.txt".
4. Open the archive in mode "r" and print each name from namelist().
5. Print the uncompressed size of the file using getinfo().

The archive should contain one file named seek_practice.txt. The source
file must remain unchanged. Running the program again overwrites the ZIP.

Hint: archive.write(input_path, "seek_practice.txt") sets the name inside
the ZIP, rather than storing the full path.

Optional: 
* Create a number of text files
* Append them to the exisint zip file
* Print as much information as you can about each file, or a single file

* Create a class ZipHandler, with a class method "Package_this()" that takes a list of filenames, and an archive name, and creates the zip file
* Create another method, "Get_info()" that gets information about all files in the archive, and prints the statistics to a "Summary.txt" file thats save alongside the zip. This method should take a path to a zip as input
* "The "Package_this()" method should automatically call the get info method after its done, unless told not to. bool flag is explicitly set to False.
"""

import os
import zipfile

lesson_folder = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(lesson_folder, "Data", "seek_practice.txt")
output_folder = os.path.join(lesson_folder, "Output")
archive_path = os.path.join(output_folder, "task3_practice.zip")

# Write your code here.
