"""
CHECK AND LOAD PICKLED DATA

Use the files created in Task 1:
    Output/students_checked.pkl
    Output/students_checked_info.txt

1. Check that both files exist. If either is missing, print an error and stop.
2. Read the hash from the text file.
3. Read the pickle file as bytes and calculate its SHA-256 hash. Check it
   against the recorded hash.
4. Only when the hashes match, load those same bytes and print the data.
   If they do not match, print an error and do not load the pickle.

Test a successful load. Then change the hash in the text file or change the
pickle file, and check that loading stops. Run Task 1 again to recreate both
files when needed, including if they were created by the earlier task version.

Hints:
- file.read().strip() reads the hash without the trailing newline.
- hashlib.sha256(data_bytes).hexdigest() calculates the hash.
- pickle.loads(data_bytes) loads an object from bytes. Hash and load the
  same bytes so the data checked is the data loaded.

Only load pickle data from a trusted source. A matching plain SHA-256 hash
does not establish trust: someone who can change both files can change the
hash too, and loading a malicious pickle can run code.
"""

import hashlib
import os
import pickle

lesson_folder = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(lesson_folder, "Output")
pickle_path = os.path.join(output_folder, "students_checked.pkl")
info_path = os.path.join(output_folder, "students_checked_info.txt")

# Write your code here.
