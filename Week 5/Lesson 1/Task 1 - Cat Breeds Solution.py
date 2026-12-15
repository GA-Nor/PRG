"""
TASK 1 SOLUTION: Cat Breeds API - Getting and Cleaning Data

This solution demonstrates:
1. Making API requests
2. Parsing JSON responses with nested structure
3. Cleaning and formatting data
4. Error handling
"""

import requests


# Step 1: Store the API URL with parameter
url = "https://catfact.ninja/breeds?limit=1"

# Step 2: Make a GET request
print("Fetching cat breed data...")
response = requests.get(url, timeout=5)

# Step 3: Parse the response to JSON
data = response.json()

print(f"Response status: {response.status_code}")
print(f"Response type: {type(data)}\n")

# Step 4: Navigate to the breed data
# The response is a dictionary with a "data" key containing a list of breeds
breeds_list = data.get("data", [])

print(f"Number of breeds in response: {len(breeds_list)}\n")

# Step 5: Extract the first breed from the list
if breeds_list:
    breed = breeds_list[0]
    
    # Step 6: Extract breed information using .get() for safe access
    breed_name = breed.get("breed", "Not available")
    country = breed.get("country", "Not available")
    origin = breed.get("origin", "Not available")
    coat = breed.get("coat", "Not available")
    pattern = breed.get("pattern", "Not available")
    
    # Step 7: Display the information nicely (cleaned/formatted)
    print("=" * 70)
    print("CAT BREED INFORMATION")
    print("=" * 70)
    print(f"Breed: {breed_name}")
    print(f"Country: {country}")
    print(f"Origin: {origin}")
    print(f"Coat: {coat}")
    print(f"Pattern: {pattern}")
    print("=" * 70)

else:
    print("Error: No breed data found in response")

