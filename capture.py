from scapy.all import sniff, IP
import pandas as pd
import time

data = []

def process_packet(pkt):
    if IP in pkt:
        data.append({
            "src_ip": pkt[IP].src,
            "dst_ip": pkt[IP].dst,
            "length": len(pkt),
            "protocol": pkt[IP].proto,
            "port": 0,
            "timestamp": time.time()
        })

print("Capturing packets... (10 seconds)")

sniff(prn=process_packet, timeout=10)

df = pd.DataFrame(data)
df.to_csv("network_data.csv", index=False)

print("Saved", len(df), "packets")