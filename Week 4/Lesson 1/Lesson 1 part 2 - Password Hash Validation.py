"""
PASSWORD HASH VALIDATION

#What we are using in this lesson, along with a description:

hashlib.sha256() # Create SHA256 hash object
.hexdigest() # Convert hash to hexadecimal string

os.path.join # Combine paths
os.path.dirname # Get folder
os.path.abspath # Get full path
os.path.exists # Check path exists
os.mkdir # Make folder

File options:
open(file, "r") # read file
open(file, "r+") # read and write file
open(file, "w") # write file
open(file, "x") # create file if not exists
open(file, "a") # append to file

exit(1) - If error occurs, exit the program with code 1, this just means there was an error.

What we are doing:
- We store the file paths and check that the required files exist
- Then we read the hashes from the hash file, and store each entry in a Collection (set)
- Then we read the passwords from the passwords file, and for each entry we:
  - Generate its hash and check against the hashes set
  - If it there is a match, we add it to a list
        - We add it as a tuple, because we want both the plain text password, and the resulting hash, for later use
        - Ex: list_of_matches.append(("password123", "ef92b778bafe771e89245b89ecbc4ccf"))
  - If it doesn't match, we ignore it, do nothing
- The we create the Output folder, if it doesn't already exist
- Then we write our listed of matched results to a result file
  
"""
import os
import hashlib

"""
Setup paths and check files
"""

# Get the folder containing this script
lesson_folder = os.path.dirname(os.path.abspath(__file__))
print("Script folder:", lesson_folder)

# Store the data folder path in a variable (this should contain the password hash file)
data_dir = os.path.join(lesson_folder, "Data")
print("Data folder:", data_dir)

# Check that the data folder exists
if not os.path.exists(data_dir):
    print(f"Error: Data folder not found at {data_dir}")
    exit(1)

# Define paths to input files
# passwords.txt - contains plaintext passwords
# hashes.txt - contains SHA256 hashes
passwords_file = os.path.join(data_dir, "passwords.txt")
hashes_file = os.path.join(data_dir, "hashes.txt")

# Check if both input files exist
if not os.path.isfile(passwords_file):
    print(f"Error: Passwords file not found at {passwords_file}")
    exit(1)

if not os.path.isfile(hashes_file):
    print(f"Error: Hashes file not found at {hashes_file}")
    exit(1)

print(f"Found passwords file: {passwords_file}")
print(f"Found hashes file: {hashes_file}")


# Read the password hashes from the hashes file
print("\n--- Reading password hashes ---")
#We are using a set to store hashes, could also be a list
hashes_set = set()
with open(hashes_file, "r", encoding="utf-8") as file:
    for line in file:
        hash_value = line.strip()
        if hash_value != "":  # Skip empty lines
            hashes_set.add(hash_value)
            print(f"Loaded hash: {hash_value}")

print(f"Total hashes loaded: {len(hashes_set)}")


# Read passwords and generate their SHA256 hashes
print("\n--- Checking passwords against hashes ---")


matches = []  # (password, hash) pairs

with open(passwords_file, "r", encoding="utf-8") as file:
    for line in file:
        password = line.strip()
        if password != "":  # Skip empty lines
            # Generate SHA256 hash of the password we're currently processing
            password_hash = hashlib.sha256(password.encode()).hexdigest() 
            print(f"Password: '{password}' -> Hash: {password_hash}")
            
            # Check if this hash matches any in our hashes file
            if password_hash in hashes_set:
                print(f"Matching hash found")
                matches.append((password, password_hash))


print(f"\nTotal matches found: {len(matches)}")


# Create the output folder if it doesn't exist
print("\n--- Creating the output folder ---")
output_dir = os.path.join(lesson_folder, "Output")

if not os.path.exists(output_dir):
    os.mkdir(output_dir)
    print(f"Output folder created: {output_dir}")
else:
    print(f"Output folder already exists: {output_dir}")


# Write the matched hashes to Result.txt
print("\n--- Writing the results to file ---")
result_file = os.path.join(output_dir, "Result.txt")

with open(result_file, "w", encoding="utf-8") as file:
    for password, matched_hash in matches:
        file.write(f"Password:  {password}     Matching Hash:   {matched_hash}\n")

print(f"Results written to: {result_file}")



