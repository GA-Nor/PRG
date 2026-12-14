"""
TASK 3: Politiloggen API - Police Events by District

Objective:
Fetch police events from the Politiloggen API Atom feed, extract the data,
clean it, and present it to the user.

The API endpoint: https://api.politiloggen.politiet.no/feeds/atom
This returns an XML/Atom feed of police events for the specified district.

Your Task:
1. Specify a district (e.g., "Oslo", "Bergen", "Trondheim")
2. Make a GET request to the API with the district parameter
3. Parse the XML response
4. Extract event information from the feed
5. Clean and format the data
6. Display the events in a readable format

What you'll learn:
- Working with real-world APIs
- Understanding different response formats (XML/Atom feeds)
- Parsing XML data from APIs
- Extracting nested data
- Processing and formatting event information

API Parameters:
- districts: District name (Oslo, Bergen, Stavanger, etc.)

The response is an Atom feed (XML format) with entries containing:
- title: Event title
- summary: Event description
- updated: When the event was updated
- content: Full event details

Expected output format:
==================================================
POLICE EVENTS - Oslo
==================================================

1. Event Title
   Summary: ...
   Updated: ...

2. Event Title
   ...

==================================================
Total events: 5
==================================================
"""

import requests
#For this, we need to parse text in XML format
from xml.etree import ElementTree as ET

#When testing, beware of excessive requests to the API
# TODO: Write your code below

# Step 1: Choose a district
district = "Oslo"

# Step 2: Build the API URL with the district parameter
url = "https://api.politiloggen.politiet.no/feeds/atom"
params = {
    "districts": district
}

# Step 3: Make a GET request
# Your code here

# Step 4: Parse the XML response
# Note: The response is XML/Atom format, not JSON
# You can access the response text directly
# Your code here

# Step 5: Extract event entries from the XML
# Look for <entry> tags in the XML
# Each entry contains: <title>, <summary>, <updated>
# Your code here

# Step 6: Display the events
# When you have a working solution, add error handling and then sort the code into functions, then into a class where you only pass the URL into a method (get_data()) and get sorted data back

# Your code here



