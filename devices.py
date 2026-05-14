device_map = {
    "192.168.1.1": "Router",
    "192.168.1.7": "My Laptop",
    "192.168.1.10": "Phone",
    "192.168.1.15": "CCTV"
}

def get_device(ip):
    return device_map.get(ip, "External Device")