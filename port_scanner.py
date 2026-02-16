import sys
import socket

target = socket.gethostbyname(input('Enter the IP address: '))

print(f'Scanning target {target}')

try:
    for port in range(1, 150):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)
        result = s.connect_ex((target, port))
        if result == 0:
            print(f'Port {port} is open')
        s.close()
except:
    print('\n Leaving...')
    sys.exit(0)