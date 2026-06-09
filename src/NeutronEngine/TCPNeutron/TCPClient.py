import socket

class TCPClient:
    """
    Module for create TCP client.
    """
    
    @staticmethod
    def send(ip: str, port: int, message: bytes, timeout: float = 5.0) -> bytes:
        """
        Send a message to a TCP server and return the response
        
        Args:
          ip (str): ip address,
          port (int): port number,
          message (bytes): message to send,
          timeout (float): socket timeout in seconds
          
        Return:
          bytes: response from the server
          
        Example:
          >>> response = TCPClient.send('127.0.0.1', 8888, b'Hello World!', 5.0) # timeout it is not necessary to specify.
          >>> print(response)
          b'Hello World!'
        """
        
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.timeout(timeout)
            client.connect((ip, port))
            client.sendall(message)
            return client.recvfrom(4096)
        