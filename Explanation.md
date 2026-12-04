Project Overview:
                 A simple Python TCP port scanner built with the socket library to check which ports are open on a target host.
OOP Structure: 
                 Uses a PortScanner class to keep target, timeout, and open_ports organized in one place.
Automatic Socket Cleanup:
                         Uses a with statement so each socket closes automatically after checking a port.
Connection Check: 
                 Uses settimeout() to avoid long waits and connect_ex() where return value 0 means the port is open.
Error Handling: 
                 OSError:Uses try/except with OSError (for OS/network/firewall-level errors) and KeyboardInterrupt (Ctrl+C) so the program does not crash mid-scan.
                 Invalid Target Handling: Catches socket.gaierror and prints "Invalid target address." when a hostname or target address cannot be resolved.
Local Testing: 
             Tested safely on 127.0.0.1 and found open ports [135, 445] running on local Windows services.
Responsible Use: 
                 Only scan systems and networks you own or have permission to test
