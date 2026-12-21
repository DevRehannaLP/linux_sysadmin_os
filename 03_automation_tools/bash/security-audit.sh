#!/bin/bash

# Script: security-audit.sh
# Purpose: Check for common security misconfigurations (e.g., world-writable files)
# Author: RehannaLP
# Date: $(date +%Y-%m-%d)

echo "Starting Security Audit..."
echo "----------------------------------------"
echo "[*] Checking for world-writable files in /etc..."

# Find files in /etc that are world-writable (-perm -0002)
# Redirect stderr (2) to /dev/null to hide "Permission denied" errors
find /etc -type f -perm -0002 2>/dev/null

echo "[*] Check complete."
echo "----------------------------------------"
echo "[*] Checking for users with UID 0 (Root equivalents)..."

# Use awk to look at /etc/passwd.
# -F: sets the separator to a colon.
# $3 == 0 checks if the 3rd column (UID) is 0.
# If true, print the 1st column (Username).
awk -F: '$3 == 0 {print $1}' /etc/passwd

echo "[*] Check complete."
echo "----------------------------------------"
echo "[*] Checking for active listening network ports..."

# -t: TCP ports
# -u: UDP ports
# -l: Only show Listening sockets
# -n: Show Numeric ports (don't slow down by resolving DNS names)
ss -tuln

echo "----------------------------------------"
echo "[*] Security Audit Complete. Stay safe out there."
