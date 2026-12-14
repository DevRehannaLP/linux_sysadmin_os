# 03 Automation Tools

Bash and Python scripts for everyday Linux administration tasks: system checks,
monitoring, log analysis, and security basics. Each script is small, runs on its
own, and is tested on Ubuntu.

## Bash

| Script | What It Does |
| ------ | ------------ |
| [sysinfo.sh](./bash/sysinfo.sh) | Reports user, hostname, OS, memory, disk, and uptime |
| [systemcheck.sh](./bash/systemcheck.sh) | System health check: date, user, uptime, disk usage, and firewall (ufw) status |
| [disk-monitor.sh](./bash/disk-monitor.sh) | Logs disk usage and directory size, and warns above a set threshold |
| [memory-monitor.sh](./bash/memory-monitor.sh) | Checks available memory on a loop and warns when it drops below a threshold. |
| [signature-tool.sh](./bash/signature-tool.sh) | Prints a colored signarture banner for terminal sessions |

## Python

| Script | What It Does |
| ------ | ------------ |
| [sysinfo.py](./python/sysinfo.py) | Python version of the system info report |
| [log-analyzer.py](./python/log-analyzer.py) | Parses logs to speed up troubleshooting |
| [net-scanner.py](./python/net-scanner.py) | Shows devices on my network |
| [password-strength-checker.py](./python/password-strength-checker.py) | Scores password strength with hidden input |
| [file-organizer.py](./python/file-organizer.py) | Sorts files into folders by extension, with a perview mode before anything moves. See [example](#example-file-organizerpy) below. |

## Running a script

```bash
# Bash
chmod +x bash/sysinfo.sh
./bash/sysinfo.sh

# Python
python3 python/log-analyzer.py
```

## Example: file-organizer.py

Preview first. Nothing moves yet.

```bash
python3 file-organizer.py ~organizer_test
```

```text
WOULD MOVE: a.txt -> txt/
WOULD MOVE: b.pdf -> pdf/
WOULD MOVE: c.jpg -> jpg/
WOULD MOVE: d.sh -> sh/

4 files would be mnoved.
Run again with --run to apply.
```

Then apply it:

```bash
python3 file-organizer.py ~/organizer_test --run to apply.
```

```text
python3 file-organizer.py ~/organizer_test
MOVE: a.txt -> txt/
MOVE: b.pdf -> pdf/
MOVE c.jpg -> jpg/
MOVE: d.sh -> sh/

4 files(s) moved.
```

## Notes

- Scripts are written and tested on Ubuntu under Kitty Terminal in VMware Pro.
- Only run `net-scanner.py` on networks you own or have permission to scan.
