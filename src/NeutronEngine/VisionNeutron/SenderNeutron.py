from scapy.all import send, IP, TCP, UDP, ICMP

class SenderNeutron:
    """
    Packet sender toolkit for crafting and sending custom network packets.

    This class provides static methods to send TCP, UDP, and ICMP packets
    with spoofable source IP addresses and ports.
    """

    @staticmethod
    def sender_tcp(src_ip: str, dst_ip: str, src_port: int, dst_port: int, payload: str = ""):
        """
        Sends a custom TCP packet.

        Args:
            src_ip (str): Source IP address (can be spoofed).
            dst_ip (str): Destination IP address.
            src_port (int): Source port number.
            dst_port (int): Destination port number.
            payload (str, optional): Data to send inside the TCP segment. Defaults to empty string.

        Example:
            >>> SenderNeutron.sender_tcp('1.2.3.4', '93.184.216.34', 12345, 80, 'GET / HTTP/1.1')
        """
        packet = IP(src=src_ip, dst=dst_ip) / TCP(sport=src_port, dport=dst_port) / payload
        send(packet, verbose=False)

    @staticmethod
    def sender_udp(src_ip: str, dst_ip: str, src_port: int, dst_port: int, payload: str = ""):
        """
        Sends a custom UDP datagram.

        Args:
            src_ip (str): Source IP address (can be spoofed).
            dst_ip (str): Destination IP address.
            src_port (int): Source port number.
            dst_port (int): Destination port number.
            payload (str, optional): Data to send inside the UDP datagram. Defaults to empty string.

        Example:
            >>> SenderNeutron.sender_udp('1.2.3.4', '8.8.8.8', 54321, 53, b'\\x00\\x01')
        """
        packet = IP(src=src_ip, dst=dst_ip) / UDP(sport=src_port, dport=dst_port) / payload
        send(packet, verbose=False)

    @staticmethod
    def sender_icmp(dst: str, payload: bytes = b''):
        """
        Sends a custom ICMP Echo Request (ping) packet.

        Args:
            dst (str): Destination IP address.
            payload (bytes, optional): Custom data to attach to the ICMP packet. Defaults to empty.

        Example:
            >>> SenderNeutron.sender_icmp('8.8.8.8', b'ping')
        """
        packet = IP(dst=dst) / ICMP() / payload
        send(packet, verbose=False)