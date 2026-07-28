# Security Log Analyzer

A Python-based security log analysis tool that analyzes authentication logs and identifies potentially suspicious login activity.

## Features

- Reads authentication log files
- Counts successful and failed login attempts
- Extracts IP addresses associated with failed logins
- Tracks failed login attempts by IP address
- Detects potential brute-force activity using a configurable threshold

## Technologies

- Python
- Git
- Visual Studio Code

## Example Output

Security Log Analyzer

Successful logins: 3  
Failed logins: 6

Failed IP Addresses:

203.0.113.25: 5 failed attempts  
198.51.100.42: 1 failed attempt

Security Alerts:

ALERT: Potential brute-force activity detected from 203.0.113.25

## Purpose

This project was created to practice Python programming and demonstrate basic cybersecurity log analysis and threat-detection concepts.