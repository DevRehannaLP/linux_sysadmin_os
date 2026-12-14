#!/usr/bin/env python3
"""log-analyzer.py - scans a log file for CRITICAL, ERROR, and WARNING lines
and saves a summary report.

Usage:
    python3 log-analyzer.py [logfile] [report_file]

Defaults: sample_system.log -> log_report.txt
"""

import os
import sys


def read_log(filename):
    with open(filename, "r", errors="replace") as f:
        return f.readlines()


def analyze_log(lines):
    criticals, errors, warnings = [], [], []

    for line in lines:
        upper = line.upper()
        if "CRITICAL" in upper:
            criticals.append(line.strip())
        elif "ERROR" in upper:
            errors.append(line.strip())
        elif "WARNING" in upper:
            warnings.append(line.strip())

    return criticals, errors, warnings


def get_status(criticals, errors, warnings):
    if criticals:
        return "*** DANGER - CRITICAL EVENTS DETECTED ***"
    if errors:
        return "!! ATTENTION - Errors found, review needed"
    if warnings:
        return "-- NOTICE - Warnings present, monitor closely"
    return "ALL CLEAR - System looks healthy"


def build_report(criticals, errors, warnings, status):
    report = ["=== LOG ANALYSIS REPORT ===", status, ""]
    sections = (("CRITICALS", criticals), ("ERRORS", errors), ("WARNINGS", warnings))
    for label, items in sections:
        report.append(f"{label}: {len(items)}")
        report.extend(f"  {line}" for line in items)
        report.append("")
    return "\n".join(report)


def main():
    log_file = sys.argv[1] if len(sys.argv) > 1 else "sample_system.log"
    report_file = sys.argv[2] if len(sys.argv) > 2 else "log_report.txt"

    if not os.path.isfile(log_file):
        print(f"Error: log file '{log_file}' not found.")
        sys.exit(1)

    lines = read_log(log_file)
    criticals, errors, warnings = analyze_log(lines)
    status = get_status(criticals, errors, warnings)
    report = build_report(criticals, errors, warnings, status)

    print(report)
    with open(report_file, "w") as f:
        f.write(report + "\n")
    print(f"Report saved to {report_file}")

    # Non-zero exit when critical events exist, so other scripts can react
    sys.exit(2 if criticals else 0)


if __name__ == "__main__":
    main()
