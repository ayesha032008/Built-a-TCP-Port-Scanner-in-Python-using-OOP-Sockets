import socket


class PortScanner:
    def __init__(self, target, timeout=1.0):
        self.target = target
        self.timeout = timeout
        self.open_ports = []

    def scan_port(self, port):
        """Check a single TCP port on the target host."""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                result = sock.connect_ex((self.target, port))
                return result == 0
        except OSError:
            return False

    def scan_ports(self, ports):
        """Scan a list or range of ports and store open ones."""
        self.open_ports = []
        try:
            for port in ports:
                if self.scan_port(port):
                    self.open_ports.append(port)
        except KeyboardInterrupt:
            print("\nScan stopped by user.")
        return self.open_ports


if __name__ == "__main__":
    try:
        scanner = PortScanner(target="127.0.0.1", timeout=0.5)
        common_ports = [21, 22, 80, 135, 139, 443, 445, 3389, 8080]

        found = scanner.scan_ports(common_ports)
        print(f"Target: {scanner.target}")
        print(f"Open ports: {found}")
    except socket.gaierror:
        print("Invalid target address.")