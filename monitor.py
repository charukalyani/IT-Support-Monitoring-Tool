import psutil
import socket
import datetime
import csv
import os
import time
import argparse

# Thresholds (you can tune these)
CPU_WARNING = 70
CPU_CRITICAL = 90

RAM_WARNING = 70
RAM_CRITICAL = 90

DISK_WARNING = 80
DISK_CRITICAL = 90

LOG_FILE = "support_log.csv"


def check_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        return True
    except OSError:
        return False


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_ram_usage():
    memory = psutil.virtual_memory()
    return memory.percent


def get_disk_usage():
    # For Windows, monitoring C: drive
    disk = psutil.disk_usage("C:\\")
    return disk.percent


def evaluate_status(cpu, ram, disk, internet_ok):
    """
    Returns overall status: OK, WARNING, CRITICAL
    based on thresholds.
    """
    if not internet_ok:
        return "WARNING (No Internet)"

    levels = []

    # CPU
    if cpu >= CPU_CRITICAL:
        levels.append("CRITICAL")
    elif cpu >= CPU_WARNING:
        levels.append("WARNING")

    # RAM
    if ram >= RAM_CRITICAL:
        levels.append("CRITICAL")
    elif ram >= RAM_WARNING:
        levels.append("WARNING")

    # DISK
    if disk >= DISK_CRITICAL:
        levels.append("CRITICAL")
    elif disk >= DISK_WARNING:
        levels.append("WARNING")

    if "CRITICAL" in levels:
        return "CRITICAL"
    elif "WARNING" in levels:
        return "WARNING"
    else:
        return "OK"


def init_log_file():
    # Create CSV with header if not exists
    file_exists = os.path.isfile(LOG_FILE)
    if not file_exists:
        with open(LOG_FILE, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "timestamp",
                "internet",
                "cpu_percent",
                "ram_percent",
                "disk_percent",
                "status"
            ])


def log_entry(timestamp, internet_ok, cpu, ram, disk, status):
    with open(LOG_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            timestamp,
            "Connected" if internet_ok else "Disconnected",
            cpu,
            ram,
            disk,
            status
        ])


def run_health_check():
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    internet_ok = check_internet()
    cpu = get_cpu_usage()
    ram = get_ram_usage()
    disk = get_disk_usage()

    status = evaluate_status(cpu, ram, disk, internet_ok)

    # Console output (for support engineer)
    print("=" * 50)
    print(f"Time        : {timestamp}")
    print(f"Internet    : {'Connected' if internet_ok else 'Disconnected'}")
    print(f"CPU Usage   : {cpu}%")
    print(f"RAM Usage   : {ram}%")
    print(f"Disk Usage  : {disk}% (C: drive)")
    print(f"Overall Stat: {status}")
    print("=" * 50)

    # Log to CSV
    log_entry(timestamp, internet_ok, cpu, ram, disk, status)


def main():
    parser = argparse.ArgumentParser(
        description="Advanced IT Support Monitoring Tool"
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="Run a single health check and exit."
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=60,
        help="Interval in seconds between checks (continuous mode). Default: 60s"
    )

    args = parser.parse_args()

    init_log_file()

    if args.once:
        # Single run (for manual support checks)
        run_health_check()
        print(f"Report saved to {LOG_FILE}")
    else:
        # Continuous monitoring (like a lightweight monitoring agent)
        print("Starting continuous monitoring...")
        print(f"Interval: {args.interval} seconds. Press Ctrl + C to stop.\n")
        try:
            while True:
                run_health_check()
                time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\nMonitoring stopped by user.")
            print(f"All reports saved to {LOG_FILE}")


if __name__ == "__main__":
    main()
