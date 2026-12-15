"""
COMMAND LINE ARGUMENTS:
- When you run a program, you can pass information to it
- Example: python script.py 192.168.1
- The script can then use that information

HOW IT WORKS:
- sys.argv is a list of arguments
- sys.argv[0] = script name
- sys.argv[1] = first argument
- sys.argv[2] = second argument
- etc.
"""

import sys

# Show command line args
print(sys.argv)

#"If you run: python scriptName.py hello 192.168.1

#script_name = sys.argv[0]  - 'scriptName.py'
#arg1 = sys.argv[1]         - 'hello'
#arg2 = sys.argv[2]         - '192.168.1'

# To use args, we get them from sys.argv
import sys

# If no args provided, show error
if len(sys.argv) < 2:
    print('Error: Please provide an argument')
    sys.exit(1)
else:
    arg = sys.argv[1]
    print(f'You provided the following arguments: {arg}')


# Check if network arg is given
if len(sys.argv) < 2:
    print('Usage: python script.py <network>')
    sys.exit(1)


network = sys.argv[1]
print(f'Scanning network: {network}')

print("Scanning network: 192.168.1\n")


#Combining a port scanner with CLI args
import socket
import sys

# 1. Get the host from command line
if len(sys.argv) < 2:
    print("Usage: python script.py <host>")
    sys.exit(1)

host = sys.argv[1]

# 2. Define common ports
port = 22

# 3. Check port using a socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(1)

result = sock.connect_ex((host, port))
sock.close()

if result == 0:
    print(f"[+] {host}:{port} is OPEN")
else:
    print(f"[-] {host}:{port} is CLOSED")



# 1. Gets 'host' from command line (sys.argv[1])")
# 2. Creates a list of ports to check")
# 3. For the port
#    - Creates a socket")
#    - Tries to connect")
#    - Closes the socket")
#    - Prints if port is open or closed\n")

#Usage:
# python script.py localhost")
# python script.py 192.168.1.1")
# python script.py google.com\n")


#Named Arguments with --port, --host, etc.

import argparse

parser = argparse.ArgumentParser(description='Port scanner')
parser.add_argument('--host', required=True, help='Host to scan')
parser.add_argument('--port', type=int, default=22, help='Port to check')

args = parser.parse_args()

print(f"Scanning {args.host}:{args.port}")


print("\nUsage:")
print("  python script.py --host 192.168.1.1 --port 80")
print("  python script.py --host localhost --port 443")
print("  python script.py --host 10.0.0.1  (uses default port 22)\n")

print("Output:")
print("  Scanning 192.168.1.1:80\n")

#Benefits of named arguments:")
#  Order doesn't matter
#  More readable than positional
#  Type conversion (type=int)
#  Default values (default=22)
#  Automatic --help

