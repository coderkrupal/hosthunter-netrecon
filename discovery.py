# discovery.py
import socket

COMMON_PORTS = [80, 443]

def is_host_alive(host, timeout=1):
    for port in COMMON_PORTS:
        try:
            s = socket.socket()
            s.settimeout(timeout)
            s.connect((host, port))
            s.close()
            return True
        except:
            continue
    return False
