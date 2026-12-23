"""
Credentials.csv contains:
    username,passwords,mfa

The passwords field contains 1-3 passwords separated by semicolons. The
current password is always first.

leaked_credentials.txt contains:
    username,SHA256

Your program should write credentials_results.csv with:
    username,password,Tested,No_MFA,Password_Reused,Low_Entropy,Leaked_PW

Suggested approach:
1. Prepare all file paths with os.path.
2. Read one line at a time and split CSV values with split(",").
3. Split each password history with split(";").
4. Build a set of (username, hash) pairs from the leaked credentials file.
5. Implement each credential check as a separate function.
6. Build one result row per user.
7. Put "Failed" rows before "OK" rows and write the output file.
8. Count the requested categories and write Report.txt.
9. Handle missing files and malformed input without crashing unexpectedly.

Shannon entropy in bits can be calculated for a password by:
    -sum(count * log2(count / password_length))

Only os, hashlib, and math are needed.
"""

import hashlib
import math
import os


# Prepare paths relative to this script, so it works from any directory.
BASE_DIR = 
CREDENTIALS_PATH = 
LEAKED_PATH = 
RESULTS_PATH = 
REPORT_PATH = 


#If you find the functions are too much of a guide, feel free to start from scratch.


def read_credentials(path):
    """Read valid users as (username, passwords, mfa_enabled) tuples."""
    records = []

    # TODO: Open the file with UTF-8 encoding.
    # TODO: Remove the line ending and skip the header.
    # TODO: Split each row into username, password history, and MFA.
    # TODO: Convert True/False text to a Boolean.
    # TODO: Add the processed record to records.

    return records


def read_leaked_credentials(path):
    """Return a set of (username, lowercase_sha256_hash) pairs."""
    leaked = set()

    # TODO: Open the file and skip its header.
    # TODO: Split each row at the comma.
    # TODO: Validate that the second field is a 64-character SHA-256 hash.
    # TODO: Add each (username, hash) pair to leaked.

    return leaked


def needs_mfa(mfa_enabled):
    """Return True when the user must set up MFA."""
    # TODO: Return True for users whose MFA value is False.
    return False


def password_reused(passwords):
    """Return True when the current password appears later in its history."""
    # TODO: Compare passwords[0] with every older password.
    return False


def shannon_entropy(password):
    """Calculate and return the password's Shannon entropy in bits."""
    # TODO: Count how often each character occurs.
    # TODO: For every character type, subtract count * log2(count / length)
    #       from zero and return the result.
    return 0.0


def has_low_entropy(password):
    """Return True when the current password has less than 60 bits."""
    # TODO: Use shannon_entropy(password) and compare it with 60.0.
    return False


def has_leaked_password(username, current_password, leaked_credentials):
    """Return True when the current password matches a leaked hash."""
    # TODO: Encode current_password as UTF-8.
    # TODO: Hash it with hashlib.sha256(...).hexdigest().
    # TODO: Test whether (username, hash) is present in leaked_credentials.
    return False


def check_credentials(records, leaked_credentials):
    """Create the output rows and place all failed credentials first."""
    results = []

    # TODO: For every record, run the four checks above.
    # TODO: Set Tested to "Failed" if any check returns True; otherwise "OK".
    # TODO: Append this row:
    #       [username, current_password, Tested, No_MFA,
    #        Password_Reused, Low_Entropy, Leaked_PW]
    # TODO: Sort the rows so Failed appears before OK.

    return results


def write_results(path, results):
    """Write the header and one comma-separated result per line."""
    # TODO: Open the output path for writing with UTF-8 encoding.
    # TODO: Write the required header.
    # TODO: Join each result row with commas and write it to the file.
    pass


def write_report(path, results):
    """Count the result categories and write Report.txt."""
    # TODO: Total is len(results).
    # TODO: Count users with MFA by checking that No_MFA is False.
    # TODO: Count Password_Reused, Low_Entropy, and Leaked_PW True values.
    # TODO: Calculate each percentage as count / total * 100.
    # TODO: Write the five required report lines to path.
    pass



# TODO: Check that both input files exist with os.path.isfile.
# TODO: Read the credentials and leaked hashes.
# TODO: Check the credentials, write the output, and print a summary.
# TODO: Write Report.txt with the category totals and percentages.
# TODO: Handle OSError and malformed data appropriately.
pass


