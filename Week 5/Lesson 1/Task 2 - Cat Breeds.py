"""
TASK 2: Cat Breeds API - Expand to Multiple Breeds

Objective:
Expand on Task 1 to fetch and display information on 10 cat breeds.

The API endpoint: https://catfact.ninja/breeds?limit=10
This returns 10 cat breeds per page.

Your Task:
1. Make a GET request to fetch 10 breeds
2. Parse the JSON response
3. Extract the breed list from the response
4. Loop through each breed and display the information
5. Format the output nicely for the user

Expected output:
==================================================
CAT BREEDS DATABASE
==================================================

1. Abyssinian
   Country: Ethiopia
   Origin: Natural/Standard
   Coat: Short
   Pattern: Ticked

2. Aegean
   Country: Greece
   Origin: Natural/Standard
   Coat: Medium
   Pattern: Tabby

... (8 more breeds)

==================================================
Total breeds displayed: 10
==================================================
"""

import requests


# TODO: Write your code below

# Step 1: Store the API URL with limit=10
url = "https://catfact.ninja/breeds?limit=10"

# Step 2: Make a GET request
# Your code here

# Step 3: Parse the response to JSON
# Your code here

# Step 4: Extract the breed list from the "data" key
# Your code here

# Step 5: Loop through each breed and display information
# Use enumerate to get the index starting from 0
# For each breed, extract: breed, country, origin, coat, pattern
# Display with nice formatting

# When you have a working solution, add error handling and then sort the code into functions, then into a class where you only pass the URL into a method (get_data()) and get sorted data back

# Your code here
