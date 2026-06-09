import socket
import threading

class TCPServer:
    """
    Module for creating TCP server.
    """
    
    run = False

    @staticmethod
    def start(ip: str, port: int, backlog: int = 5) -> None:
        """
        Start a TCP server.

        Args:
            ip (str): ip adress
            port (int): port number
            backlog (int): maximum number of queued connections

        Example:
            >>> TCPServer.start('127.0.0.1', 8888, 20)
        """
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind((ip, port))
        server.listen(backlog)
        server.settimeout(1.0)
        TCPServer.run = True

        while TCPServer.run:
            try:
              client, addr = server.accept()
              threading.Thread(target=TCPServer._handle_client, args=(client, addr)).start()
            except socket.timeout:
                continue
            
    @staticmethod
    def _handle_client(client: socket.socket, addr: tuple) -> None:
        """
        Private method to handle individual client connections.

        Args:
            client (socket.socket): Client socket object.
            addr (tuple): Client address (ip, port).
        """
        print(f"Accepted connection from {addr}")
        with client:
            data = client.recv(1024)
            if data:
                print(f"Received: {data.decode('utf-8')}")
                client.sendall(b"OK")
                
                
    @staticmethod
    def stop() -> None:
        """
        Stop a TCP server.
        Args: not
        """
        
        TCPServer.run = False
        
        
        
                
        