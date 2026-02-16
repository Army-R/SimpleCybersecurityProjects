import socket

hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)

print(f'Machine name is: {hostname}')
print(f'IP address is: {ip}')