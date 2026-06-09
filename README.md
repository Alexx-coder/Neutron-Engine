# **Neutron Engine**
[![Apache License 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0) 


**Neutron Engine** – `network toolkit for pentesting: TCP/UDP, sniffer, ARP-spoof, SSH, port scan, IP geolocation.`

> **Developer: `Alexx-coder or alexx (GitHub)`**

> **Version: `0.1.0`**

> **License: `Apache License 2.0`**

> **[Neutron Engine on GitHub](https://github.com/Alexx-coder/Neutron-Engine.git)**

> **Install:**

```bash
pip install Neutron-Engine
```

## Acknowledgements

**This project uses:**

- **[Scapy](https://github.com/secdev/scapy) `(GPL-2.0)`**

- **[Paramiko](https://github.com/paramiko/paramiko) `(LGPL-2.1)`**

- **[Netifaces](https://github.com/al45tair/netifaces) `(MIT)`**

- **[Requests](https://github.com/psf/requests) `(Apache-2.0)`**

---


# **Modules**

- **IPAddressNeutron** – local/public IP, network scanning
- **RemoteNeutron** – SSH client & server
- **TCPNeutron** – TCP client/server
- **UDPNeutron** – UDP client/server
- **VisionNeutron** – ARP spoofing, packet sniffer and sender


# Example

> **The documentation is available in the docstrings**

> **If you want to see docstring: need use a help(NeutronEngine) in python**

```python
from NeutronEngine.VisionNeutron import SniffNeutron
packets = SniffNeutron.start(10, filters='tcp port 80')
for packet in packets:
    print(packet.summary())
```

