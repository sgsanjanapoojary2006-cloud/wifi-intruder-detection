import subprocess
import platform
import re

def ping_sweep(ip_base):
    print("Pinging devices...")
    
    for i in range(1, 255):
        ip = f"{ip_base}.{i}"
        
        if platform.system().lower() == "windows":
            subprocess.call(f"ping -n 1 -w 100 {ip} > nul", shell=True)
        else:
            subprocess.call(f"ping -c 1 {ip} > /dev/null", shell=True)


def get_devices():
    output = subprocess.check_output("arp -a", shell=True).decode()
    
    devices = []
    
    for line in output.split("\n"):
        match = re.search(r"(\d+\.\d+\.\d+\.\d+)\s+([a-f0-9\-]+)", line.lower())
        
        if match:
            ip = match.group(1)
            mac = match.group(2).replace("-", ":")
            
            devices.append({
                "ip": ip,
                "mac": mac.upper()
            })
    
    return devices


def scan_network(ip_range):
    # Extract base IP (example: 192.168.1)
    ip_base = ".".join(ip_range.split(".")[:3])
    
    ping_sweep(ip_base)
    
    devices = get_devices()
    
    return devices