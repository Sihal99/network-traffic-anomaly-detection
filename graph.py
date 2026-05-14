import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results.csv")

if df.empty:
    print("No data found. Run realtime.py first.")
    exit()

df["index"] = range(len(df))

anomaly = df[df["risk"] == "Anomaly"]
normal = df[df["risk"] == "Normal"]

plt.plot(normal["index"], normal["packet_size"], label="Normal Traffic")
plt.scatter(anomaly["index"], anomaly["packet_size"], color="red", label="Anomaly")

plt.title("Network Traffic Anomaly Detection")
plt.xlabel("Packet Index")
plt.ylabel("Packet Size")
plt.legend()

plt.show()