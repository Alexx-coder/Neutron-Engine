import socket, ipaddress, os, re, subprocess, platform, netifaces

class LocalAddressNeutron:
    
    """
    Module for work with network 
    """
    
    @staticmethod
    def get_local_ip() -> str:
        
        """
        Defines your local ip in your network.
        
        Args: not.
        """
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            sock.connect(('8.8.8.8', 1))
            ip = sock.getsockname()[0]
        except Exception:
            ip = '127.0.0.1'
        finally:
            sock.close()
        return ip

    @staticmethod
    def gen_network() -> str:
        
        """
        Return network and netmask in formate CIDR for active interface
        
        Example: 'your_ip.0/24' or '10.0.0.0/8'
        """
        
        ip = LocalAddressNeutron.get_local_ip()
        for iface in netifaces.interfaces():
          addrs = netifaces.ifaddresses(iface)
          if netifaces.AF_INET in addrs:
            for addr in addrs[netifaces.AF_INET]:
                if addr.get('addr') == ip:
                    netmask = addr.get('netmask')
                    if netmask:
                        network = ipaddress.IPv4Network(f"{ip}/{netmask}", strict=False)
                        return str(network)
                    
        parts = ip.split('.')
        return f"{parts[0]}.{parts[1]}.{parts[2]}.0/24"

    
    @staticmethod
    def scan_arp(timeout=1) -> list:
        
        """
        Scanning local network through cache ARP.
        He performs command 'arp -a' and print her result, for getting list ip addresses and their mac addresses
        
        Args: timeout=1 (it's already worth it)
        
        Example: 
         >>> result = LocalAddressNeutron.scan_arp()
         >>> print(result) 
         
        Example print:
          192.168.1.1           aa:bb:cc:dd:ee:ff     dynamic
          192.168.1.50          11:22:33:44:55:66     dynamic
        
        """
        
        result = []
        try:
            output = subprocess.check_output(['arp', '-a'], timeout=timeout, text=True)
            lines = output.splitlines()
            for line in lines:
                match = re.search(r'(\d+\.\d+\.\d+\.\d+)\s+([a-fA-F0-9\-]+)', line)
                if match:
                    ip = match.group(1)
                    mac = match.group(2)
                    result.append({'ip': ip, 'mac': mac})
        except Exception:
            pass
        return result
    
    @staticmethod
    def ping(ip: str, timeout=1):
        
      """
      It's special utility ping (Packet Internet Groper), she sends ICMP request on ip and answer.
      
      Args:
        ip (str): ip address,
        timeout=1 (it's already worth it)
        
      Example:
        >>> ping = LocalAddressNeutron.ping('127.0.0.1')
        >>> print(ping)
        
      Example print:
        True 'or' False
      """
      
      if platform.system().lower() == 'windows':
        timeout_ms = timeout * 1000
        cmd = ['ping', '-n', '1', '-w', str(timeout_ms), ip]
      else:
        cmd = ['ping', '-c', '1', '-W', str(timeout), ip]
    
      try:
        subprocess.run(cmd, capture_output=True, timeout=timeout + 0.5)
        return True
      except subprocess.TimeoutExpired:
        return False
      except Exception:
        return False
            
            
    
    