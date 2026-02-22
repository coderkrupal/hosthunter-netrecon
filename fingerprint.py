# fingerprint.py

def identify_service(banner):
    if not banner:
        return "unknown"

    banner = banner.lower()

    if "apache" in banner:
        return "Apache HTTP Server"
    elif "nginx" in banner:
        return "Nginx"
    elif "microsoft-iis" in banner:
        return "Microsoft IIS"
    elif "ssh" in banner:
        return "OpenSSH"
    elif "ftp" in banner:
        return "FTP Server"
    else:
        return "unknown"
