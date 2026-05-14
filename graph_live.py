import pandas as pd
import matplotlib.pyplot as plt
import time

FILE = "results.csv"

plt.ion()  # live mode

fig, ax = plt.subplots()

while True:
    try:
        df = pd.read_csv(FILE)

        df["index"] = range(len(df))

        normal = df[df["risk"] == "Normal"]
        anomaly = df[df["risk"] == "Anomaly"]

        ax.clear()

        ax.plot(normal["index"], normal["packet_size"], label="Normal", color="green")
        ax.scatter(anomaly["index"], anomaly["packet_size"], color="red", label="Anomaly")

        ax.set_title("Live Network Traffic Analysis")
        ax.set_xlabel("Packet Index")
        ax.set_ylabel("Packet Size")
        ax.legend()

        plt.pause(2)

    except Exception as e:
        print("Waiting for data...", e)
        time.sleep(2)