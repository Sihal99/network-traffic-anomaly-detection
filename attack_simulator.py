import socket
import time

target = "127.0.0.1"

print("Starting attack simulation...")

for port in range(20, 200):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.1)

    try:
        s.connect((target, port))
    except:
        pass

    s.close()
    print("Scanning port", port)
    time.sleep(0.01)