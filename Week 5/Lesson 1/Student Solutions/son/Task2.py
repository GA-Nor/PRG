import requests

# TODO: Write your code below this line

# Step 1: Store the API URL with parameter
url = "https://catfact.ninja/breeds?limit=10"

# Step 2: Make a GET request
# Your code here

def getresp(data):
    response = requests.get(data, timeout=5)
    print(f"Status code: {response.status_code}")
    return response

# Step 3: Parse the response to JSON
# Your code here
def parse(rep):
    data = rep.json()
    return data

# Step 4: Navigate to the breed data
# The response has a "data" key with a list of breeds
# Your code here

def bread_get(data):
    breeds = []
    for index, breed in enumerate(data["data"], start=0):
        print(f"{index}: {breed['breed']}")
        breeds.append(breed)
    return breeds

# Step 5: Extract the first breed

# Step 6: Extract breed information
# Your code here
def extract_breed_info(breed):
    return {
        "breed": breed["breed"],
        "country": breed["country"],
        "origin": breed["origin"],
        "coat": breed["coat"],
        "pattern": breed["pattern"]
    }

# Step 7: Display the information nicely
# Your code here
def display_bread_info(breed_info):
    print(f"Breed: {breed_info['breed']}")
    print(f"Country: {breed_info['country']}")
    print(f"Origin: {breed_info['origin']}")
    print(f"Coat: {breed_info['coat']}")
    print(f"Pattern: {breed_info['pattern']}")

# When you have a working solution, add error handling and then sort the code into functions, then into a class where you only pass the URL into a method (get_data()) and get sorted data back

try:
    data = getresp(url)
    parsed_data = parse(data)
    for breed in bread_get(parsed_data):
        breed_info = extract_breed_info(breed)
        display_bread_info(breed_info)

except requests.RequestException as error:
    print(f"Request failed: {error}")

except (ValueError, KeyError, TypeError) as error:
    print(f"Invalid response data: {error}")
