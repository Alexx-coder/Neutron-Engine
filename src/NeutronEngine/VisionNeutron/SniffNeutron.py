from scapy.all import sniff

class SniffNeutron:
    """Packet sniffer with support for BPF filters and custom callbacks.

    This class provides a simple interface to capture network packets
    using Scapy's sniff() function. It supports interface selection,
    BPF filters, and prints packet summaries by default.
    """

    @staticmethod
    def start(count: int, iface: str = None, filters: str = None):
        """
        Captures a specified number of network packets.

        Args:
            count (int): Number of packets to capture.
            iface (str, optional): Network interface name (e.g., 'eth0', 'wlan0').
                                   If None, Scapy automatically chooses the default.
            filters (str, optional): BPF filter string (e.g., 'tcp port 80').

        Returns:
            list: A list of captured Packet objects.

        Example:
            >>> # Capture 10 HTTP packets
            >>> packets = SniffNeutron.start(10, filters='tcp port 80'
            >>> packets = SniffNeutron.start(5, iface='wlan0')
        """
        packets = sniff(count=count, iface=iface, filter=filters, prn=SniffNeutron._callback)
        return packets

    @staticmethod
    def _callback(packet):
        """
        Internal callback function called for each captured packet.

        Prints a one-line summary of the packet (e.g., 'Ether / IP / TCP 192.168.1.1:80 > 192.168.1.50:54321').

        Args:
            packet: A Scapy packet object.
        """
        print(packet.summary())