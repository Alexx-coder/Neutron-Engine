import paramiko
import os
import threading
import socket
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

class SSHServer:
    
    """
    Module for run SSH server using module 'paramiko'
    For rsa key we are using module 'cryptography'
    
    """
    
    def __init__(self, host='0.0.0.0', port=2222, key_file=None):
        self.host = host
        self.port = port
        self.key_file = key_file or self._generate_key()
        self.host_key = paramiko.RSAKey(filename=self.key_file)

    def _generate_key(self):
        
        """
        Generation rsa key
        
        File = 'rsa_private.pem'
        Public Exponent = 65537
        Size key = 2048
        
        Formate = TraditionOpenSSL
        """
        
        key_file = "rsa_private.pem"
        if not os.path.exists(key_file):
            key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
            with open(key_file, 'wb') as f:
                f.write(key.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.TraditionalOpenSSL,
                    encryption_algorithm=serialization.NoEncryption()
                ))
        return key_file

    class _Handler(paramiko.ServerInterface):
        def __init__(self, auth_callback):
            super().__init__()
            self.event = threading.Event()
            self.auth_callback = auth_callback

        def check_channel_request(self, kind, chanid):
            if kind == 'session':
                return paramiko.OPEN_SUCCEEDED
            return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

        def check_auth_none(self, username):
            return paramiko.AUTH_SUCCESSFUL

        def check_auth_password(self, username, password):
            if self.auth_callback and self.auth_callback(username, password):
                return paramiko.AUTH_SUCCESSFUL
            return paramiko.AUTH_FAILED

    def start(self, auth_callback=None, command_callback=None):
        
        """
        Start a SSH server and accepts connections.
        
        Host: 0.0.0.0
        Port: 2222 (we aren't using ssh port 22, but using another port)

        Args:
          auth_callback: None (default)
          command_callback: None (default)
          
        Recommendations:
          For authorizations connections need create function auth

        Example:
          >>> def auth(username, password):
          >>>   return username == 'user' and password == 'pass' # It's simple auth, but may using through environment or file
          >>> server = SSHServer(host='0.0.0.0', port=2222)
          >>> server.start(auth_callback=auth)
          
          
        How plug client:
          1. There are two options: Reverse Shell (ClientReverseNeutron) and Simple Client (ClientNeutron)
          2. Choose an option
          3. Follow the paragraph 'Example' in your version

          
        
        """
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((self.host, self.port))
        sock.listen(100)
        print(f"SSH Server launched on {self.host}:{self.port}")

        while True:
            client, addr = sock.accept()
            print(f"Connect from {addr}")
            transport = paramiko.Transport(client)
            transport.add_server_key(self.host_key)

            server = self._Handler(auth_callback)
            try:
                transport.start_server(server=server)
            except Exception as e:
                print(f"Error: {e}")
                continue

            chan = transport.accept(20)
            if chan is None:
                continue
            print("Authentication completed")
            chan.send("Welcome to SSH Server!\n")

            if command_callback is None:
                print("Interactive mode. Type commands for client ('exit' to quit)")
                while True:
                    cmd = input("cmd> ")
                    if cmd.lower() == 'exit':
                        chan.send('exit\n')
                        break
                    chan.send(cmd + '\n')
                    try:
                        result = b''
                        while True:
                            chunk = chan.recv(4096)
                            if not chunk:
                                break
                            result += chunk
                            if len(chunk) < 4096:
                                break
                        print(result.decode('utf-8', errors='ignore'), end='')
                    except Exception as e:
                        print(f"Error receiving result: {e}")
                        break
            else:
                while True:
                    try:
                        command = chan.recv(1024).decode('utf-8').strip()
                        if not command or command == 'exit':
                            chan.send("Goodbye\n")
                            break
                        if command_callback:
                            command_callback(chan, command)
                        else:
                            chan.send(f"Unknown command: {command}\n")
                    except Exception:
                        break

            transport.close()