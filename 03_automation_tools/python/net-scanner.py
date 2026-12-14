#!/usr/bin/env python3
"""net-scanner.py - simple TCP port scanner for a single host.

Only scan hosts you own or have permission to test.

Usage:
    python3 net-scanner.py                       # prompts for input
    python3 net-scanner.py 127.0.0.1 1 1024      # host, start port, end port
"""

import socket
import sys
from concurrent.futures import ThreadPoolExecutor


def scan_port(host, port, timeout=1):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, port)) == 0


def service_name(port):
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def scan_host(host, ports):
    print("\n=== Network Scanner ===")
    print(f"Scanning host: {host}")
    print(f"Ports: {ports[0]} - {ports[-1]}\n")

    with ThreadPoolExecutor(max_workers=50) as pool:
        results = pool.map(lambda p: (p, scan_port(host, p)), ports)
        open_ports = [p for p, is_open in results if is_open]

    for port in open_ports:
        print(f" [OPEN] Port {port} ({service_name(port)})")

    print(f"\nScan complete. {len(open_ports)} open port(s) found.")


def get_input():
    if len(sys.argv) == 4:
        host, start, end = sys.argv[1:4]
    else:
        host = input("Enter host to scan (e.g. 127.0.0.1): ").strip()
        start = input("Enter start port: ")
        end = input("Enter end port: ")

    try:
        start, end = int(start), int(end)
    except ValueError:
        sys.exit("Error: ports must be numbers.")

    if not (1 <= start <= end <= 65535):
        sys.exit("Error: use ports 1-65535, with start no greater than end.")

    return host, start, end


def main():
    host, start, end = get_input()

    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        sys.exit(f"Error: cannot resolve host '{host}'.")

    print("Reminder: only scan hosts you own or have permission to test.")
    scan_host(ip, range(start, end + 1))


if __name__ == "__main__":
    main()
