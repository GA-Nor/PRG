"""
INTRODUCTION TO APIS WITH THE REQUESTS LIBRARY

Summary of concepts:
- What is an API?
- How to use the requests library to fetch data
- Parsing JSON responses
- Error handling

What we are doing:
- Making a GET request to the Cat Facts API
- Examining the response
- Extracting data from the response
"""

import requests
import json


# The API endpoint we want to call
url = "https://catfact.ninja/fact"

print(f"Fetching data from this URL: {url}")

# Actually make the request
response = requests.get(url, timeout=5)

# Example parameters for the Get() method: 
# params (optional) – A dictionary, list of tuples, or bytes to send as a query string.
# allow_redirects (optional, default True) – Boolean to enable/disallow automatic redirects.
# auth (optional, default None) – A tuple (username, password) for HTTP authentication.
# cert (optional, default None) – A string or tuple specifying a certificate file and/or key for SSL verification.
# cookies (optional, default None) – A dictionary of cookies to send with the request.
# headers (optional, default None) – A dictionary of custom HTTP headers.
# timeout (optional, default None) – A number or tuple specifying how many seconds to wait for a connection and/or response.


# print the requests status code, and datatype of the response
print(f"Status code: {response.status_code}")
print(f"Response type: {type(response)}")

#This is what the response looks like in JSON:
print(response.text)

#Convert the response to Python data (JSON to dictionary)
data = response.json()

# Print the JSON data type, the keys of the new dict and the full response
print(f"\nData type: {type(data)}")
print(f"Data keys: {data.keys()}")
print(f"\nFull response:")
print(json.dumps(data))


# The data is a dict with the fact and length as keys, and the text / character length as values
# Access the data like a dictionary, dict['fact']
fact = data["fact"]
length = data["length"]

print(f"Fact: {fact}")
print(f"Length: {length}")



# Lets collect multiple facts, since facts are random, we just loop and collect the responses, and store then in a list

# We prepare an empty list
facts_list = []

# Loop to get 5 facts (0,1,2,3,4)
for i in range(5):
    # Make the request
    response = requests.get(url, timeout=5)
    # decode JSON response to a python object (in this case a dict)
    data = response.json()
    
    # Store the entire dictionary in the list
    facts_list.append(data)
    print(f"Stored fact {i + 1}")

print(f"\nTotal facts stored: {len(facts_list)}")


# Print all stored facts
print("\nAll stored facts:")
# When looping through a dict in a list, use enumerate to get index and value
# index is our fact number used for display
# fact_data is each dict in the list
# [
#   {"fact": "The Maine Coone is the only native American long haired breed.", "length": 62}
#   {"fact": "The Maine Coone is the only native American long haired breed.", "length": 62}
#   {"fact": "The Maine Coone is the only native American long haired breed.", "length": 62}
# ]
for index, fact_data in enumerate(facts_list):
    # Print each value of the keys 'fact' and 'length'
    print(f"{index + 1}. {fact_data['fact']}")
    print(f"   Length: {fact_data['length']}")
    


"""
"""