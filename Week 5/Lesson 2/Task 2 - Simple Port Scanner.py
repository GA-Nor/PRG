"""
Simple Port Scanner

================================================================================
STEP 1: HARDCODED VALUES (Required)
================================================================================

REQUIREMENTS:
1. Create a socket to check if ports are open
2. Use hardcoded host and ports
3. Print results in format: "[+] host:port is OPEN" or "[-] host:port is CLOSED"

EXAMPLE HARDCODED VALUES:
- host = "localhost"
- ports = [22, 80, 443]

EXPECTED OUTPUT:
[+] localhost:22 is OPEN
[-] localhost:80 is CLOSED
[-] localhost:443 is CLOSED

HINTS:
- Use socket.socket(socket.AF_INET, socket.SOCK_STREAM)
- Use socket.connect_ex() to test ports
- Use settimeout(1) to avoid waiting forever
- Remember to close the socket


================================================================================
OPTIONAL STEP 2: COMMAND LINE ARGUMENTS
================================================================================

REQUIREMENTS:
1. Accept --host and --ports from command line using argparse OR sys.argv
2. Parse ports as comma-separated list (e.g., "22,80,443")
3. Convert ports from strings to integers

EXAMPLE USAGE:
python "Task 2 - Simple Port Scanner.py" --host localhost --ports 22,80,443

HINTS:
- Use argparse or sys.argv for arguments
- Use .split(',') to split port list
- Use int() to convert port strings to integers


================================================================================
OPTIONAL STEP 3: CLASS-BASED APPROACH
================================================================================

REQUIREMENTS:
1. Move all scanning logic into a PortScanner class
2. __init__(self, host, ports) - initialize with host and ports
3. check_port(self, port) - check if single port is open
4. scan(self) - scan all ports and return results as list of dictionaries
5. Result dictionary format: {'host': '...', 'port': ..., 'status': '...'}

EXAMPLE:
scanner = PortScanner("localhost", [22, 80, 443])
results = scanner.scan()
for result in results:
    print(f"[{'+' if result['status'] == 'OPEN' else '-'}] {result['host']}:{result['port']} is {result['status']}")

HINTS:
- Store results in a list before returning
- Status should be "OPEN" or "CLOSED"
- Keep the check_port() method from Step 1


================================================================================
OPTIONAL STEP 4: CSV OUTPUT
================================================================================

REQUIREMENTS:
1. After scanning, write results to CSV file: "scan_results.csv"
2. CSV columns: DateTime, Host, Port, Result
3. DateTime format: YYYY-MM-DD HH:MM:SS
4. Result values: "OPEN" or "CLOSED"

EXAMPLE CSV:
DateTime,Host,Port,Result
2026-12-15 12:02:37,localhost,22,OPEN
2026-12-15 12:02:37,localhost,80,CLOSED
2026-12-15 12:02:37,localhost,443,CLOSED

HINTS:
- Use csv module and open() for file writing
- Use datetime.now().strftime('%Y-%m-%d %H:%M:%S') for timestamp
- Use results list from scan()


================================================================================
YOUR CODE HERE:
================================================================================
"""

import socket


# STEP 1: HARDCODED VALUES
# TODO: Create a function or add code to scan hardcoded host and ports

# STEP 2 (OPTIONAL): Add argparse or sys.argv to accept --host and --ports

# STEP 3 (OPTIONAL): Move logic into a PortScanner class

# STEP 4 (OPTIONAL): Write results to CSV file