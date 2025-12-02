import psutil
import socket
import datetime

def check_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        return "Connected"
    except:
        return "Disconnected"

def get_cpu_usage():
    return psutil.cpu_percent(interval=1)

def get_ram_usage():
    memory = psutil.virtual_memory()
    return memory.percent

def get_disk_usage():
    disk = psutil.disk_usage('C:\\')
    return disk.percent

def create_log(data):
    with open("support_log.txt", "a") as file:
        file.write(data + "\n")

def main():
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    internet_status = check_internet()
    cpu = get_cpu_usage()
    ram = get_ram_usage()
    disk = get_disk_usage()

    report = f"""
Time: {time}
Internet: {internet_status}
CPU Usage: {cpu}%
RAM Usage: {ram}%
Disk Usage: {disk}%
-----------------------------
"""

    print(report)
    create_log(report)

    print("✅ System status saved in support_log.txt")

if __name__ == "__main__":
    main()
