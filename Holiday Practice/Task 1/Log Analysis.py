
"""
This is solvable by using only the os module for this task.
If you feel you need additional functionality, you may import other modules as necessary.
Look at the files to get an idea of how to handle the data.

Part 1: read, clean and analyse the logs in the Data folder.
    traffic_log.txt
    downloads.txt

Part 2: read and validate the indicators from Data/week.csv.
    week.csv
        IPs
        URLs
        Sha256
    
    Indicator | Valid rows | Unique values 
    URL       | 892        | 855 
    IP        | 352        | 342 
    SHA-256   | 273        | 263 

Cross check the cleaned logs from Part 1 (traffic_log.txt and downloads.txt) against the indicators in week.csv and write the matches to MATCHES_PATH.
Example output found in sample_matches.csv

Remember to handle errors when reading and processing the files.

Additional info in TASK.md
"""


import os

#Prepare the paths using os.path.dirname .abspath and .join
#All files are in the Data folder
BASE_DIR = 
TRAFFIC_PATH = 
DOWNLOADS_PATH = 
RISK_PATH = 
MATCHES_PATH = 


