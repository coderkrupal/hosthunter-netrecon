# main.py
import ipaddress
from concurrent.futures import ThreadPoolExecutor
from scanner import scan_port
from discovery import is_host_alive
from fingerprint import identify_service
import json
import sys
import time
from colorama import init, Fore, Style

import sys
import time
from colorama import init, Fore, Style

init(autoreset=True)

banner = r"""
██╗  ██╗ ██████╗ ███████╗████████╗██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗██████╗ 
██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
███████║██║   ██║███████╗   ██║   ███████║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝
██╔══██║██║   ██║╚════██║   ██║   ██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
██║  ██║╚██████╔╝███████║   ██║   ██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║
╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
"""

subtitle = "[ Host Discovery | Port Scanner | Network Recon Engine ]"
author = ">> Developed for Authorized Security Testing Only <<"


def slow_print(text, color=Fore.RED, delay=0.002):
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(delay)
    print(Style.RESET_ALL)


PORT_RANGE = range(1, 1025)
THREADS = 100


def scan_host(host):
    print(f"[+] Checking host {host}")
    if not is_host_alive(host):
        print(f"[-] {host} is down")
        return None

    print(f"[+] {host} is alive. Scanning ports...")
    results = []

    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        futures = [executor.submit(scan_port, host, port) for port in PORT_RANGE]

        for future in futures:
            result = future.result()
            if result:
                result["service"] = identify_service(result["banner"])
                results.append(result)

    return {"host": host, "open_ports": results}


def main():
      print(Fore.RED + Style.BRIGHT)
      slow_print(banner, Fore.RED, 0.0005)
      print(Fore.GREEN + Style.BRIGHT + subtitle.center(90))
      print(Fore.CYAN + author.center(90))
      print(Fore.RED + "-" * 90)
      print(Fore.YELLOW + "[*] Initializing HostHunter Engine...")
      time.sleep(0.5)
      print(Fore.YELLOW + "[*] Loading Recon Modules...")
      time.sleep(0.5)
      print(Fore.GREEN + "[+] System Ready.\n")

      target = input("Enter IP or CIDR (e.g. 192.168.1.0/24): ")

      network = ipaddress.ip_network(target, strict=False)

      full_results = []

      for host in network.hosts():
        result = scan_host(str(host))
        if result:
            full_results.append(result)

      with open("scan_results.json", "w") as f:
        json.dump(full_results, f, indent=4)

      print("[+] Scan complete. Results saved to scan_results.json")


if __name__ == "__main__":
    main()
