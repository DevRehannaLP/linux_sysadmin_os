#!/usr/bin/env bash
# systemcheck.sh - quick system health check: date, user, uptime, disk, firewall
# Usage: ./systemcheck.sh   (firewall check needs sudo)

echo "=== System Check ==="
echo "Date: $(date)"
echo "User: $(whoami)"
echo "Directory: $(pwd)"
echo "Uptime: $(uptime -p)"
echo "Disk Usage: $(df -h ~ | tail -1 | awk '{print $5}') used"

# Firewall check
if ! command -v ufw >/dev/null 2>&1; then
  echo -e "Firewall: \e[33mNOT INSTALLED\e[0m"
else
  firewall_status=$(sudo ufw status 2>/dev/null)

  case "$firewall_status" in
  "Status: active"*)
    echo -e "Firewall: \e[32mACTIVE\e[0m"
    ;;
  "Status: insactive"*)
    echo -e "Firewall: \e[31mINACTIVE\e[0m"
    ;;
  *)
    echo -e "Firewall: \e[33mUNKNOWN (Check failed)\e[0m"
    ;;
  esac
fi
