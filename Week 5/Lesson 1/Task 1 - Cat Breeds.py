"""
TASK 1: Cat Breeds API - Getting and Cleaning Data

Objective:
Fetch cat breed data from an API and clean/format the response.

The API endpoint: https://catfact.ninja/breeds?limit=1
This returns breed data with pagination. The actual breeds are in the "data" key.

Your Task:
1. Make a GET request to the API
2. Parse the JSON response
3. Extract the breed information from the nested structure
4. Clean/format the data (remove unnecessary fields, format nicely)
5. Display the breed information in a readable way

What you'll learn:
- Making API requests with requests.get()
- Understanding API parameters (?limit=1)
- Parsing JSON responses
- Working with nested dictionaries and lists
- Data cleaning and formatting

Instructions:
1. Import the requests library
2. Store the API URL in a variable
3. Make a GET request
4. Convert the response to JSON
5. Navigate the response structure to find the breed data
   (Hint: response has a "data" key that contains a list)
6. Extract the first breed from the data list
7. Display breed information: name, country, origin, coat, pattern
8. Handle any errors

Expected output should look something like:
==================================================
CAT BREED INFORMATION
==================================================
Breed: Abyssinian
Country: Ethiopia
Origin: Natural/Standard
Coat: Short
Pattern: Ticked
==================================================

Hints:
- The API returns a dictionary with many keys
- Look for the "data" key which contains a list of breeds
- Use data["data"][0] to get the first breed
- Each breed is a dictionary with keys: breed, country, origin, coat, pattern
- Use .get() to safely access dictionary keys
"""

import requests


# TODO: Write your code below this line

# Step 1: Store the API URL with parameter
url = "https://catfact.ninja/breeds?limit=1"

# Step 2: Make a GET request
# Your code here

# Step 3: Parse the response to JSON
# Your code here

# Step 4: Navigate to the breed data
# The response has a "data" key with a list of breeds
# Your code here

# Step 5: Extract the first breed
# Your code here

# Step 6: Extract breed information
# Your code here

# Step 7: Display the information nicely
# Your code here

# When you have a working solution, add error handling and then sort the code into functions, then into a class where you only pass the URL into a method (get_data()) and get sorted data back