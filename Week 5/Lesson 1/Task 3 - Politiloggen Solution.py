"""
TASK 3 SOLUTION: Politiloggen API - Police Events by District

Fetches and displays police events from the Politiloggen API Atom feed.
"""

import requests
from xml.etree import ElementTree as ET


# Step 1: Choose a district
district = "Oslo"

# Step 2: Build the API URL with the district parameter
url = "https://api.politiloggen.politiet.no/feeds/atom"
params = {
    "districts": district
}

# Step 3: Make a GET request
print(f"Fetching police events for {district}...")
response = requests.get(url, params=params, timeout=5)

print(f"Response status: {response.status_code}\n")

# Step 4: Parse the XML response
# The response is Atom feed format (XML)
root = ET.fromstring(response.content)

# Define the Atom namespace
ns = {"atom": "http://www.w3.org/2005/Atom"}

# Step 5: Extract event entries from the XML
entries = root.findall("atom:entry", ns)

# Step 6: Display the events
print("=" * 70)
print(f"POLICE EVENTS - {district}")
print("=" * 70)
print()

for index, entry in enumerate(entries):
    # Extract information from each entry
    title = entry.find("atom:title", ns)
    summary = entry.find("atom:summary", ns)
    updated = entry.find("atom:updated", ns)
    
    title_text = title.text if title is not None else "No title"
    summary_text = summary.text if summary is not None else "No description"
    updated_text = updated.text if updated is not None else "No date"
    
    # Display event
    print(f"{index + 1}. {title_text}")
    print(f"   Summary: {summary_text}")
    print(f"   Updated: {updated_text}")
    print()

print("=" * 70)
print(f"Total events: {len(entries)}")
print("=" * 70)
