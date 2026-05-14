import pandas as pd

# read captured data
df = pd.read_csv("network_data.csv")

# check if data exists
print("Rows:", len(df))

if len(df) == 0:
    print("No data found. Run capture.py again.")
    exit()

# packet count per IP
df["packet_count"] = df.groupby("src_ip")["src_ip"].transform("count")

# time gap
df["time_gap"] = df.groupby("src_ip")["timestamp"].diff().fillna(0)

# connection pattern
df["connection_pattern"] = df.groupby("src_ip")["dst_ip"].transform("nunique")

# save processed file
df.to_csv("processed_data.csv", index=False)

print("Processed data saved.")