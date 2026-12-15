"""
ARGPARSE: Converting command line flags to argparse

Original command:
  python script.py -sSvVp p

Flags breakdown:
  -s  = silent flag
  -S  = sudo/scan flag
  -v  = verbose flag
  -V  = version flag
  -p  = port (takes an argument)
"""

import argparse

parser = argparse.ArgumentParser(description='Port scanner with options')

# Boolean flags (store_true means they're off by default, turn on when present)
parser.add_argument('-s', '--silent', action='store_true', help='Silent mode')
parser.add_argument('-S', '--sudo', action='store_true', help='Sudo/scan mode')
parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
parser.add_argument('-V', '--version', action='version', version='1.0')

# Argument flag (takes a value)
parser.add_argument('-p', '--port', type=int, help='Port to scan')

args = parser.parse_args()

print(f"Silent: {args.silent}")
print(f"Sudo: {args.sudo}")
print(f"Verbose: {args.verbose}")
print(f"Port: {args.port}")


# USAGE EXAMPLES:
# python newfile.py -s
# python newfile.py -sSvVp 22
# python newfile.py --silent --sudo --verbose --port 80
# python newfile.py -p 443
# python newfile.py -V
# python newfile.py -h
