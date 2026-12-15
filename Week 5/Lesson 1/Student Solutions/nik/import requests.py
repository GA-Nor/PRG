import requests
import json

url = "https://catfact.ninja/breeds?limit=1"

print(f"Fetching data from this URL: {url}")

response = requests.get(url, timeout=5)

print(f"Status code: {response.status_code}")
print(f"Response type: {type(response)}")

#print (response.text)

data = response.json()

print(data)

breed_info = data["data"][0]

print(f"Breed: {breed_info['breed']}")
print(f"Country: {breed_info['country']}")
print(f"Origin: {breed_info['origin']}")
print(f"Coat: {breed_info['coat']}")
print(f"Pattern: {breed_info['pattern']}")

