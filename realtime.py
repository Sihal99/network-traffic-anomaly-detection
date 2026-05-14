from scapy.all import sniff, IP
from logger import log_packet
from devices import get_device

print("Live capture started...")

def classify(size):
    if size > 900:
        return "Suspicious"
    elif size < 100:
        return "Anomaly"
    else:
        return "Normal"

def process(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        size = len(packet)

        src = get_device(src_ip)
        dst = get_device(dst_ip)

        risk = classify(size)

        print(src, "→", dst, size, risk)

        log_packet(src, dst, size, risk)

sniff(prn=process, store=0)