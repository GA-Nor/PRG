"""
TASK 2 SOLUTION: Cat Breeds API - Multiple Breeds

Fetches and displays 10 cat breeds with clean formatting.
"""

import requests


# Step 1: Store the API URL with limit=10
url = "https://catfact.ninja/breeds?limit=10"

# Step 2: Make a GET request
response = requests.get(url, timeout=5)

# Step 3: Parse the response to JSON
data = response.json()

# Step 4: Extract the breed list from the "data" key
breeds_list = data.get("data", [])

# Step 5: Loop through each breed and display information
print("=" * 70)
print("CAT BREEDS DATABASE")
print("=" * 70)
print()

for index, breed in enumerate(breeds_list):
    breed_name = breed.get("breed", "Not available")
    country = breed.get("country", "Not available")
    origin = breed.get("origin", "Not available")
    coat = breed.get("coat", "Not available")
    pattern = breed.get("pattern", "Not available")
    
    print(f"{index + 1}. {breed_name}")
    print(f"   Country: {country}")
    print(f"   Origin: {origin}")
    print(f"   Coat: {coat}")
    print(f"   Pattern: {pattern}")
    print()

print("=" * 70)
print(f"Total breeds displayed: {len(breeds_list)}")
print("=" * 70)
