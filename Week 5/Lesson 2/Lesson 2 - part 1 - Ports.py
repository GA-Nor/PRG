"""
SOCKETS AND PORTS

Concepts:
1. What are Sockets?
2. What are Ports?
"""


"""
WHAT IS A SOCKET?
- A socket is like a "telephone connection" between two computers
- It allows one program to send data to another program
- Sockets use the internet protocol (TCP/IP)

TYPES OF SOCKETS:
- TCP Socket (SOCK_STREAM): Reliable, ordered data delivery
- UDP Socket (SOCK_DGRAM): Fast, but may lose data

For this lesson, we use TCP sockets with socket.SOCK_STREAM
"""

import socket

# Create a socket object
# AF_INET = Internet Protocol (IPv4)
# SOCK_STREAM = TCP socket (reliable connection)

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Waits max 1 second, for a response
sock.settimeout(1)

# Returns 0 if port is open, non-zero if failed (port closed)
#This tries to connect to host on port 80, establishes a connection
result = sock.connect_ex(('ba.no', 80))

#Closes the connection
sock.close()

#What was the result of the connection attempt
print(f"Result: {result}")
if result == 0:
    print('Port is OPEN')
else:
    print('Port is CLOSED')


# Common result values: 
# 0 = OPEN
# 111 = Connection refused
# 110 = Connection timeout
# 61 = Connection refused (macOS)
# 10035 = Connection timeout (Windows)





"""
WHAT IS A PORT?
- A port is like a "door" on a computer
- Different services use different port numbers
- Ports range from 0 to 65535
- Numbers 0-1023 are "well-known" ports (reserved)

COMMON PORTS:
- Port 22   = SSH (secure shell, remote access)
- Port 80   = HTTP (web server)
- Port 443  = HTTPS (secure web server)
- Port 3306 = MySQL (database)
- Port 5432 = PostgreSQL (database)
- Port 8080 = Alternative HTTP (web server)
"""

# Dict of common ports
common_ports = {
    22: "SSH (remote access)",
    80: "HTTP (web server)",
    443: "HTTPS (secure web)",
    3306: "MySQL (database)",
    5432: "PostgreSQL (database)",
    8080: "Alternative HTTP"
}

# Go through each element in the dict and print the ports -> Service
# Just for presentation purposes
for port, service in common_ports.items():
    print(f"  Port {port:5d} -> {service}")



    


# Check a port on localhost

def sock_check(hosts, port_list):
    
    open_ports = []
    closed_ports = []
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    
    for h in hosts:
        for p in port_list:
            result = sock.connect_ex((h, p))
            sock.close()
            if result == 0: 
                print(f"Port {p} is open on host {h}")
                open_ports.append(p)
            else:
                print(f"Port {p} is closed on host {h}")
                closed_ports.append(p)
    
    return open_ports,closed_ports


host = ["localhost"]
ports = [21,22,23,80,8080,443]
o,c = sock_check(host,ports) 
print(o)
print(c)

