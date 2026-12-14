#!/usr/bin/env python3
"""sysinfo.py - displays key system details: OS, CPU, memory, disk, uptime.

Requires psutil:  sudo apt install python3-psutil
Usage:            python3 sysinfo.py
"""

import platform
import time

try:
    import psutil
except ImportError:
    raise SystemExit("psutil is required. Install it with: sudo apt install python3-psutil")

GB = 1024 ** 3


def get_os_info():
    print("=== System Info ===")
    print(f"OS:       {platform.system()}")
    print(f"Release:  {platform.release()}")
    print(f"Machine:  {platform.machine()}")
    print(f"Hostname: {platform.node()}")


def get_cpu_info():
    print("\n=== CPU Info ===")
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores:    {psutil.cpu_count(logical=True)}")
    print(f"CPU usage:      {psutil.cpu_percent(interval=1)}%")


def get_memory_info():
    mem = psutil.virtual_memory()
    print("\n=== Memory Info ===")
    print(f"Total:     {mem.total / GB:.2f} GB")
    print(f"Used:      {mem.used / GB:.2f} GB")
    print(f"Available: {mem.available / GB:.2f} GB")
    print(f"Usage:     {mem.percent}%")


def get_disk_info():
    disk = psutil.disk_usage("/")
    print("\n=== Disk Info (/) ===")
    print(f"Total: {disk.total / GB:.2f} GB")
    print(f"Used:  {disk.used / GB:.2f} GB")
    print(f"Free:  {disk.free / GB:.2f} GB")
    print(f"Usage: {disk.percent}%")


def get_uptime():
    seconds = int(time.time() - psutil.boot_time())
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes = rem // 60
    print("\n=== Uptime ===")
    print(f"{days}d {hours}h {minutes}m")


if __name__ == "__main__":
    get_os_info()
    get_cpu_info()
    get_memory_info()
    get_disk_info()
    get_uptime()
