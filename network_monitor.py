from scapy.all import sniff
import pandas as pd

data = []

def capture_packet(packet):
    if packet.haslayer("IP"):
        info = {
            "src_ip": packet["IP"].src,
            "dst_ip": packet["IP"].dst,
            "length": len(packet)
        }
        data.append(info)
        print(info)

print("Capturing packets...")
sniff(prn=capture_packet, count=20)

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("traffic.csv", index=False)

print("Saved to traffic.csv")


