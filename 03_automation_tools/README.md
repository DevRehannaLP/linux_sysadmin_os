# 03 — Automation Tools

A collection of Bash and Python scripts developed to support everyday Linux
administration tasks, system monitoring, troubleshooting, and security awareness.

Each tool is designed to perform a focused task, providing practical experience
with scripting, automation, and Linux system administration. Scripts are
developed and tested in an Ubuntu environment.

## Bash Scripts

| Script                                                    | What It Does                                                                                                  |
| --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| [sysinfo.sh](./bash/sysinfo.sh)                           | Reports user, hostname, OS, memory, disk, and uptime                                                          |
| [systemcheck.sh](./bash/systemcheck.sh)                   | Performs a system health check covering date, user, uptime, disk usage, and UFW firewall status               |
| [disk-monitor.sh](./bash/disk-monitor.sh)                 | Monitors disk usage and directory size, logging results and warning when usage exceeds a configured threshold |
| [memory-monitor.sh](./bash/memory-monitor.sh)             | Monitors available memory and warns when it drops below a configured threshold                                |
| [signature-tool.sh](./bash/signature-tool.sh)             | Displays a colored signature banner in the terminal                                                           |
| [web-firewall-monitor.sh](./bash/web-firewall-monitor.sh) | Performs web and firewall monitoring with error handling                                                      |
| [welcome.sh](./bash/welcome.sh)                           | Terminal welcome utility                                                                                      |

## Python Scripts

| Script                                                                | What It Does                                                                                                    |
| --------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| [sysinfo.py](./python/sysinfo.py)                                     | Python version of the system information report                                                                 |
| [log-analyzer.py](./python/log-analyzer.py)                           | Analyzes log files to assist with troubleshooting                                                               |
| [net-scanner.py](./python/net-scanner.py)                             | Identifies devices on a network                                                                                 |
| [password-strength-checker.py](./python/password-strength-checker.py) | Evaluates password strength using hidden input                                                                  |
| [file-organizer.py](./python/file-organizer.py)                       | Organizes files by extension, with preview mode, hidden-file and directory exclusions, and overwrite protection |

## Running the Scripts

### Bash

Make a script executable and run it:

```bash
chmod +x bash/sysinfo.sh
./bash/sysinfo.sh
```

### Python

Run Python scripts using Python 3:

```bash
python3 python/log-analyzer.py
```

## Example: File Organizer

The File Organizer includes a preview mode so you can inspect proposed changes
before moving files.

**Preview changes first:**

```bash
python3 python/file-organizer.py ~/organizer_test
```

Example output:

```text
WOULD MOVE: a.txt -> txt/
WOULD MOVE: b.pdf -> pdf/
WOULD MOVE: c.jpg -> jpg/
WOULD MOVE: d.sh -> sh/

4 file(s) would be moved.
Run again with --run to apply.
```

**Apply the changes:**

```bash
python3 python/file-organizer.py ~/organizer_test --run
```

Example output:

```text
MOVE: a.txt -> txt/
MOVE: b.pdf -> pdf/
MOVE: c.jpg -> jpg/
MOVE: d.sh -> sh/

4 file(s) moved.
```

## Environment and Safety

- **Operating System:** Ubuntu on VMware
- **Terminal Emulator:** Kitty
- **Shell:** Zsh
- **Languages:** Bash and Python 3

**Network Safety:** Only run `net-scanner.py` on networks you own or have
explicit permission to scan.

**Testing Philosophy:** Test carefully, understand what a script changes, and
verify its behavior before using it in a live environment.
