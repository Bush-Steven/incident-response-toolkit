import os
import subprocess

def run_cmd(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout

def show_banner():
    print("\n==============================")
    print(" INCIDENT RESPONSE TOOLKIT ")
    print("==============================\n")

def get_processes():
    print("\n[+] Running Processes:\n")
    print(run_cmd("ps aux | head -20"))

def get_open_ports():
    print("\n[+] Open Ports:\n")
    print(run_cmd("ss -tulnp"))

def get_network_connections():
    print("\n[+] Network Connections:\n")
    print(run_cmd("netstat -tunap 2>/dev/null || ss -tunap"))

def get_logged_users():
    print("\n[+] Logged-in Users:\n")
    print(run_cmd("who"))

def menu():
    while True:
        print("""
1. Running Processes
2. Open Ports
3. Network Connections
4. Logged-in Users
5. Run Full Report
6. Exit
""")

        choice = input("Select option: ")

        if choice == "1":
            get_processes()
        elif choice == "2":
            get_open_ports()
        elif choice == "3":
            get_network_connections()
        elif choice == "4":
            get_logged_users()
        elif choice == "5":
            get_processes()
            get_open_ports()
            get_network_connections()
            get_logged_users()
        elif choice == "6":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    show_banner()
    menu()
