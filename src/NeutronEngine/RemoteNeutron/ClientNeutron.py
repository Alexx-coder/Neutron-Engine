import paramiko, sys

def ssh_command(ip: str, port: int, username: str, password: str, cmd: str):
    
    """
    Simple SSH client for connecting a remote SSH server and executing a command.
    
    Args:
      ip (str): ip address of the ssh server
      port (int): number port of the ssh server
      username (str): username of the ssh server
      password (str): password of the ssh serevr
      cmd (str): command for the ssh server

    Example:
      ssh_command('127.0.0.1', 2222, 'user', 'pass', 'whoami' )
    """
    
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(ip, port=port, username=username, password=password)

    try:
        client.connect(ip, port=port, username=username, password=password)
        stdin, stdout, stderr = client.exec_command(cmd)
        output = stdout.read().decode()
        error = stderr.read().decode()
        if output:
            print(output.strip())
        if error:
            print(error.strip(), file=sys.stderr)
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        client.close()