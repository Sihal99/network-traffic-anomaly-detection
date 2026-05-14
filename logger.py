import csv
import os
from datetime import datetime

FILE = "results.csv"

def log_packet(src, dst, size, risk):

    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["time", "src_ip", "dst_ip", "packet_size", "risk"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            src,
            dst,
            size,
            risk
        ])