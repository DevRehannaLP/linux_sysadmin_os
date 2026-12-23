# Linux System Hardening Audit

**Author:** Rehanna
**Date:** December 23, 2026
**Target:** CompTIA Linux+ XK0-006 Security Objectives

## 1. User and Access Management

Password Aging for user on my Linux: (9999) Never
User priviledges with sudo: (ALL : ALL) ALL
Permit Root Login is prohibit-password
Minimum password length requirement: 8

## 2. SSH and Network Hardening

Checked for empty passwords and X11 forwarding:
`X11 Forwarding: YES`

- [TODO] NOTE - X11 Forwarding is currently enabled (a finding) and needs to be
  disabled.

Services actively listening on my network:

127.0.0.53%lo:53
127.0.0.54:53
127.0.0.1:11434
127.0.0.1:631
[::1]:631

## 3. File Permissions and Umask

Default file creation permissions: `002`

Permission on most critical password files in Linux:

-rw-r--r-- 1 root root 2964 Dec 21 01:47 /etc/passwd
-rw-r----- 1 root shadow 1375 Dec 21 01:47 /etc/shadow

## 4. Services and Logging

systemd-journald - ACTIVE

found (Failed to start apport-autoreport.service - Process error reports when
auto) - [TODO] disable apport-autoreport.service

Firewall status - INACTIVE - [TODO] Working on Firewall immediately.
