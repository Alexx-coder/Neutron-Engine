import socket

class UDPClient:
    """Simple UDP client for sending datagrams without establishing a connection.

    This class provides a static method to send raw bytes to a specified
    UDP server. It automatically creates a temporary socket, sends the data,
    and closes the socket immediately after.
    """

    @staticmethod
    def send(message: bytes, ip: str, port: int):
        """
        Sends a UDP datagram to the specified address and port.

        The socket is created, used once, and then automatically closed
        (thanks to the `with` statement). No response is expected or received.

        Args:
            message (bytes): The raw bytes to send. Strings must be encoded
                             (e.g., `b'Hello'` or `'Hello'.encode('utf-8')`).
            ip (str): Destination IPv4 address (e.g., '127.0.0.1').
            port (int): Destination port number.

        Example:
            >>> UDPClient.send(b'Hello', '192.168.1.50', 9999)
            >>> UDPClient.send('Ping'.encode('utf-8'), '8.8.8.8', 53)
        """
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
           
            sock.sendto(message, (ip, port))