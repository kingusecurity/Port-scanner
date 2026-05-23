import socket
from colorama import init, Fore
from datetime import datetime

# Initialize colorama
init()

# Logging function
def write_log(message):

    with open("scan_log.txt", "a") as log_file:

        timestamp = datetime.now()

        log_file.write(
            f"[{timestamp}] {message}\n"
        )

# Port scanner function
def scan_ports(target):

    # Common ports dictionary
    common_ports = {
        20: "FTP Data",
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        139: "NetBIOS",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL"
    }

    print(
        Fore.CYAN +
        f"\nScanning Target: {target}\n"
    )

    # Loop through ports
    for port, service in common_ports.items():

        try:

            # Create socket
            scanner = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            # Timeout
            scanner.settimeout(1)

            # Attempt connection
            result = scanner.connect_ex(
                (target, port)
            )

            # Open port
            if result == 0:

                print(
                    Fore.GREEN +
                    f"[OPEN] Port {port} - {service}"
                )

                write_log(
                    f"OPEN Port {port} - {service}"
                )

            # Close socket
            scanner.close()

        except:

            print(
                Fore.RED +
                f"Error scanning port {port}"
            )

            write_log(
                f"ERROR scanning port {port}"
            )

# Main loop
while True:

    print(Fore.CYAN + "\n=== Port Scanner ===")

    print(Fore.YELLOW + "1. Scan Target")
    print(Fore.YELLOW + "2. Exit")

    choice = input(Fore.WHITE + "Choose option: ")

    # Scan target
    if choice == "1":

        target = input(
            Fore.WHITE +
            "Enter target IP: "
        )

        scan_ports(target)

    # Exit
    elif choice == "2":

        print(Fore.CYAN + "Goodbye!")
        break

    # Invalid option
    else:

        print(
            Fore.RED +
            "\nInvalid choice!"
        )