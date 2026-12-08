import os
import hashlib
import time

lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
passwords_file = os.path.join(data_folder, "passwords.txt")
users_file = os.path.join(data_folder, "user_hashes.csv")
output_dir = os.path.join(lesson_folder, "Output")

start_time = time.perf_counter()

try:
    password_hashes = {}
    with open(passwords_file, "r", encoding="utf-8") as file:
        for line in file:
            lines = line.strip()
            pwhash = hashlib.sha256(lines.encode()).hexdigest()
            password_hashes[pwhash] = lines
            print(f"Password {lines} -> Hash {pwhash}")
    print(password_hashes)

    matches = []
    with open(users_file, "r", encoding="utf-8") as file:
        for i in file:
            line = i.strip().split(",")
            if line[1] in password_hashes:
                matches.append((line[0], password_hashes[line[1]], line[1]))
                print(f"Matching hash: {line[1]}")

    print("Writing the results to file")
    result_file = os.path.join(output_dir, "Result.txt")

    with open(result_file, "w", encoding="utf-8") as file:
        for username, password, matched_hash in matches:
            file.write(f"Username:  {username} Password:  {password}  Matching Hash:  {matched_hash}\n")
    print(f"Results written to: {result_file}")

except OSError as error:
    print(f"OS error occurred: {error}")

elapsed_time = time.perf_counter() - start_time
print(f"Script completed in {elapsed_time:.4f} seconds")
