import psutil
import time
import os

def clear():
    os.system("cls")

def get_size(bytes):
    return f"{bytes / (1024 * 1024):.2f} MB"

while True:
    clear()
    print("WINDOWS PROCESS MONITOR")
    print("=" * 60)
    print(f"{'PID':<8}{'Name':<25}{'CPU %':<10}{'Memory'}")
    print("-" * 60)

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info']):
        try:
            pid = proc.info['pid']
            name = proc.info['name']
            cpu = proc.info['cpu_percent']
            mem = get_size(proc.info['memory_info'].rss)
            print(f"{pid:<8}{name[:23]:<25}{cpu:<10}{mem}")
        except:
            pass

    print("\n1. Kill Process")
    print("2. Refresh")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        pid = int(input("Enter PID: "))
        try:
            psutil.Process(pid).terminate()
            print("Process killed")
        except:
            print("Failed")
        time.sleep(2)

    elif choice == "3":
        break