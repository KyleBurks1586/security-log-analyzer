# Security Log Analyzer

A Python-based cybersecurity tool that analyzes authentication logs to identify failed login attempts and detect potential brute-force activity.

## Overview

Security Log Analyzer demonstrates basic security monitoring and log-analysis concepts commonly used in cybersecurity and Security Operations Center (SOC) environments.

The program reads authentication log entries, identifies successful and failed login attempts, tracks failed attempts by IP address, and generates an alert when an IP address exceeds a defined failure threshold.

## Features

- Parses authentication log files
- Counts successful login attempts
- Counts failed login attempts
- Tracks failed attempts by IP address
- Detects repeated authentication failures
- Generates alerts for potential brute-force activity
- Uses configurable alert thresholds

## Example Detection

Example authentication activity:

    FAILED user=admin ip=203.0.113.25
    FAILED user=admin ip=203.0.113.25
    FAILED user=admin ip=203.0.113.25
    FAILED user=admin ip=203.0.113.25
    FAILED user=admin ip=203.0.113.25

Example analyzer output:

    Security Alerts
    ---------------
    ALERT: Potential brute-force activity detected from 203.0.113.25
    Failed attempts: 5

## Technologies

- Python
- Git
- GitHub
- Visual Studio Code

## Security Concepts Demonstrated

- Log analysis
- Authentication monitoring
- Brute-force detection
- IP address tracking
- Security alert generation
- Basic SOC monitoring concepts

## Project Structure

    security-log-analyzer/
    ├── analyzer.py
    ├── sample_auth.log
    ├── README.md
    └── .gitignore

## Usage

Run the analyzer with Python:

    python analyzer.py

The program reads the sample authentication log and displays login statistics and security alerts.

## Future Improvements

Potential future enhancements include:

- Command-line log file selection
- Configurable detection thresholds
- Timestamp analysis
- CSV/JSON report generation
- Additional suspicious login detection rules
- Integration with SIEM-style workflows

## Purpose

This project was created as a cybersecurity portfolio project to demonstrate practical Python programming, security log analysis, and basic threat-detection techniques.