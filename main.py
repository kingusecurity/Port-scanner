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

# Banner grabbing function
def grab_banner(target_ip, port):

    try:

        scanner = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        scanner.settimeout(2)

        scanner.connect((target_ip, port))

        banner = scanner.recv(1024)

        scanner.close()

        return banner.decode().strip()

    except:

        return "No banner"

# Port scanner function
def scan_ports(target, start_port, end_port):

    try:

        # Resolve hostname
        target_ip = socket.gethostbyname(target)

        print(
            Fore.CYAN +
            f"\nTarget IP: {target_ip}"
        )

    except:

        print(
            Fore.RED +
            "\nCould not resolve hostname!"
        )

        return

    print(
        Fore.CYAN +
        f"\nScanning ports {start_port}-{end_port}...\n"
    )

    # Scan ports
    for port in range(start_port, end_port + 1):

        try:

            scanner = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            scanner.settimeout(1)

            result = scanner.connect_ex(
                (target_ip, port)
            )

            # Open port
            if result == 0:

                print(
                    Fore.GREEN +
                    f"[OPEN] Port {port}"
                )

                write_log(
                    f"OPEN Port {port}"
                )

                # Attempt banner grabbing
                banner = grab_banner(
                    target_ip,
                    port
                )

                print(
                    Fore.YELLOW +
                    f"Banner: {banner}\n"
                )

                write_log(
                    f"Banner on Port {port}: {banner}"
                )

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
            "Enter target IP or domain: "
        )

        try:

            start_port = int(
                input(
                    Fore.WHITE +
                    "Start Port: "
                )
            )

            end_port = int(
                input(
                    Fore.WHITE +
                    "End Port: "
                )
            )

            scan_ports(
                target,
                start_port,
                end_port
            )

        except:

            print(
                Fore.RED +
                "\nInvalid port range!"
            )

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