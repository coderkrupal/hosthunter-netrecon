# scanner.py
import socket

def scan_port(host, port, timeout=1):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((host, port))
        if result == 0:
            banner = grab_banner(host, port)
            return {"port": port, "status": "open", "banner": banner}
        s.close()
    except:
        pass
    return None


def grab_banner(host, port):
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect((host, port))
        s.send(b"HEAD / HTTP/1.1\r\nHost: %b\r\n\r\n" % host.encode())
        banner = s.recv(1024)
        s.close()
        return banner.decode(errors="ignore")
    except:
        return None
