import socket
import threading

class UDPServer:
    """
    Module for create UDP server
    """
    
    run = False
    
    @staticmethod
    def start(ip: str, port: int) -> None:
        """
        Start a UDP server.
        
        Args:
          ip (str): ip address,
          port (int): port number
          
        Example:
          >>> UDPServer.server('127.0.0.1', 8888)
        """
        server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        server.bind((ip, port))
        server.settimeout(1.0)
        UDPServer.run = True
        
        while UDPServer.run:
            try:
                data, addr = server.recvfrom(4096)
                threading.Thread(targeе=UDPServer._handle_datagram, args=(data, addr)).start()
            except socket.timeout:
                continue
    
    @staticmethod
    def stop() -> None:
        """Stop a UDP server.
        
        Args: not
        """
        
        UDPServer.run = False
        
    @staticmethod
    def _handle_datagram(data: bytes, addr: tuple) -> None:
        
        """
        Handles an incoming UDP datagram.
        
        Args:
          data (bytes): The raw bytes received from the client.
          addr (tuple): A tuple (ip_address, port) of the client.

        Example:
          If a client sends "Hello", the output will be:
          Received: Hello
          
        """
        print(f"Received: {data.decode('utf-8')}")

    
        
        