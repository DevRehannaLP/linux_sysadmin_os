#!/bin/bash
set -e
LOG_FILE="$HOME/monitor.log"
echo "--- Monitor Started: $(date) ---" >"$LOG_FILE"
echo "Checking Web Server (nginx)..." >>"$LOG_FILE"
systemctl is-active nginx >>"$LOG_FILE" 2>&1 || true
echo "Checking Firewall (ufw)..." >>"$LOG_FILE"
systemctl is-active ufw >>"$LOG_FILE" 2>&1 || true
echo "--- Monitor Finished Successfully ---" >>"$LOG_FILE"
