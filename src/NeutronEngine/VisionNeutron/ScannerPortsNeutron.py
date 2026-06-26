import socket
import secrets


class ScannerPortsNeutron:

    """
    A mdoule for scanning ports.
    """

    COMMON_PORTS = [
    # Standart web
    80, 443, 8080, 8443,
    # cPanel / Hosting
    2052, 2053, 2082, 2083, 2086, 2087, 2095, 2096,
    # Dev-servers
    3000, 3001, 4000, 5000, 6000, 7000,
    # Root and panels
    7070, 7171, 7777, 8888, 9090,
    # proxies and load balancers
    8000, 8008, 8081, 8082, 8083, 8880,
    # No standart web
    9000, 9001, 9443, 10443,
    # Deep alternatives
    18080, 18443, 28080, 28443,
    # VPN / Tunnels
    4433, 4443, 51820,
    # Monitoring and management
    10000, 10050, 10051,
    # Different
    12345, 23456, 34567, 45678, 56789,
    11111, 22222, 33333, 44444, 55555,
    # The alternative https
    444, 4443, 4433, 9443, 10443, 11443, 12443, 13443, 14443, 15443,
    # Open ports
    20100, 20200, 20300, 20400, 20500,
    30100, 30200, 30300, 30400, 30500,
    40100, 40200, 40300, 40400, 40500,
    50100, 50200, 50300, 50400, 50500,
    # Services
    21, 20, 110, 1080, 67, 68, 53, 22, 8883,
    # DataBase
    3306, 5432, 6379, 27017
    ]

    @staticmethod
    def scan(host, ports=None, timeout=1.0):

        """
        Port scanning.

        Args:
          host: the ip address of the goal,
          ports: list of ports (default is None, use our list of ports usually),
          timeout: timeout in seconds (default 1.0 second)
        """
        if ports is None:
            ports = ScannerPortsNeutron.COMMON_PORTS
        
        open_ports = []
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(timeout)
                result = sock.connect_ex((host, port))
                if result == 0:
                    open_ports.append(port)
                sock.close()
            except:
                pass
        
        return open_ports

    @staticmethod
    def scan_random(host, count=5, timeout=1.0):

        """
        Selects count random ports from `COMMON_PORTS`.

        Args:
          host: the ip address of the goal,
          count: how many random ports to check (default 5),
          timeout: timeout in seconds (default 1.0 second)
        """
        ports = secrets.SystemRandom().sample(ScannerPortsNeutron.COMMON_PORTS, min(count, len(ScannerPortsNeutron.COMMON_PORTS)))
        return ScannerPortsNeutron.scan(host, ports, timeout)

    @staticmethod
    def get_random(open_ports):

        """
        Accepts a list of open ports.

        Args:
          open_ports: list of open ports (example: [80, 443, 22])
        """
        if not open_ports:
            return None
        return secrets.choice(open_ports)