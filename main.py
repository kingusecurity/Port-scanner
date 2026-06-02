import socket
from colorama import init, Fore
from datetime import datetime

# Initialize colorama
init(autoreset=True)


def write_log(message):
    with open("scan_log.txt", "a") as log_file:
        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        log_file.write(
            f"[{timestamp}] {message}\n"
        )


def grab_banner(ip, port):

    try:

        banner_socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        banner_socket.settimeout(2)

        banner_socket.connect((ip, port))

        banner = banner_socket.recv(
            1024
        ).decode(
            errors="ignore"
        ).strip()

        banner_socket.close()

        if banner:
            return banner

        return "No banner"

    except:

        return "No banner"


def scan_ports(target, start_port, end_port):

    try:

        target_ip = socket.gethostbyname(
            target
        )

    except socket.gaierror:

        print(
            Fore.RED +
            "\nCould not resolve hostname."
        )

        return

    print(
        Fore.CYAN +
        f"\nTarget IP: {target_ip}"
    )

    print(
        Fore.CYAN +
        f"Scanning ports {start_port}-{end_port}...\n"
    )

    open_ports = 0

    for port in range(
        start_port,
        end_port + 1
    ):

        try:

            scanner = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            scanner.settimeout(1)

            result = scanner.connect_ex(
                (target_ip, port)
            )

            if result == 0:

                open_ports += 1

                print(
                    Fore.GREEN +
                    f"[OPEN] Port {port}"
                )

                write_log(
                    f"OPEN Port {port}"
                )

                banner = grab_banner(
                    target_ip,
                    port
                )

                print(
                    Fore.YELLOW +
                    f"Banner: {banner}"
                )

                write_log(
                    f"Banner Port {port}: {banner}"
                )

            scanner.close()

        except Exception as error:

            print(
                Fore.RED +
                f"Error on port {port}: {error}"
            )

    print(
        Fore.CYAN +
        "\n========== SCAN COMPLETE =========="
    )

    print(
        Fore.GREEN +
        f"Open Ports Found: {open_ports}"
    )

    write_log(
        f"Scan finished. Open Ports: {open_ports}"
    )


while True:

    print(
        Fore.CYAN +
        "\n=== Port Scanner ==="
    )

    print(
        Fore.YELLOW +
        "1. Scan Target"
    )

    print(
        Fore.YELLOW +
        "2. Exit"
    )

    choice = input(
        Fore.WHITE +
        "Choose option: "
    )

    if choice == "1":

        target = input(
            "Enter target IP or domain: "
        )

        try:

            start_port = int(
                input(
                    "Start Port: "
                )
            )

            end_port = int(
                input(
                    "End Port: "
                )
            )

            if start_port < 1 or end_port > 65535:

                print(
                    Fore.RED +
                    "\nPorts must be between 1 and 65535."
                )

                continue

            if start_port > end_port:

                print(
                    Fore.RED +
                    "\nStart port cannot be greater than end port."
                )

                continue

            scan_ports(
                target,
                start_port,
                end_port
            )

        except ValueError:

            print(
                Fore.RED +
                "\nPlease enter valid port numbers."
            )

    elif choice == "2":

        print(
            Fore.CYAN +
            "\nGoodbye!"
        )

        break

    else:

        print(
            Fore.RED +
            "\nInvalid choice."
        )