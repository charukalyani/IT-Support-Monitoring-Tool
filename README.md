# Advanced IT Support Monitoring Tool (Windows)

This project is a Python-based monitoring utility designed for IT Support Engineers.  
It performs system health checks and generates structured CSV logs that can be used for troubleshooting and preventive maintenance.

## Features
- Internet connectivity check (using Google's DNS 8.8.8.8)
- CPU, RAM, and Disk usage monitoring
- Threshold-based status:
  - OK
  - WARNING
  - CRITICAL
- Continuous monitoring mode with configurable interval
- CSV-based logging (`support_log.csv`) – easy to open in Excel
- Command-line arguments for flexible usage

## Technologies Used
- Python 3
- psutil
- socket, csv, argparse, datetime

## Installation
```bash
pip install psutil
