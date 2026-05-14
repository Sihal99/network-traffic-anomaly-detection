import tkinter as tk
from tkinter import ttk
import pandas as pd
import os
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

FILE = "results.csv"

root = tk.Tk()
root.title("Network Security Dashboard")
root.geometry("1200x900")
root.configure(bg="#1e1e1e")

style = ttk.Style()
style.theme_use("default")

style.configure("Treeview",
                background="#2b2b2b",
                foreground="white",
                rowheight=25,
                fieldbackground="#2b2b2b")

style.map("Treeview", background=[("selected", "#444444")])

cols = ["time", "src_ip", "dst_ip", "packet_size", "risk"]

tree = ttk.Treeview(root, columns=cols, show="headings")

for c in cols:
    tree.heading(c, text=c)
    tree.column(c, width=150)

tree.pack(fill=tk.BOTH, expand=True)

label = tk.Label(root, text="", fg="white", bg="#1e1e1e", font=("Arial", 12))
label.pack()

alert_label = tk.Label(root, text="", fg="red", bg="#1e1e1e", font=("Arial", 14))
alert_label.pack()

fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(6, 8))
fig.patch.set_facecolor("#1e1e1e")

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

last_alert_time = None

def load():
    if not os.path.exists(FILE):
        return pd.DataFrame(columns=cols)

    try:
        df = pd.read_csv(FILE)
        df["time"] = pd.to_datetime(df["time"], errors='coerce')
        return df.dropna()
    except:
        return pd.DataFrame(columns=cols)

def update():
    global last_alert_time

    try:
        tree.delete(*tree.get_children())

        df = load()

        total = len(df)
        normal = len(df[df["risk"] == "Normal"])
        suspicious = len(df[df["risk"] == "Suspicious"])
        anomaly = len(df[df["risk"] == "Anomaly"])

        label.config(text=f"Total: {total} | Normal: {normal} | Suspicious: {suspicious} | Anomaly: {anomaly}")

        for _, row in df.tail(100).iterrows():

            risk = str(row["risk"]).strip()

            if risk == "Anomaly":
                tag = "red"
            elif risk == "Suspicious":
                tag = "yellow"
            else:
                tag = "green"

            tree.insert("", "end", values=(
                row["time"],
                row["src_ip"],
                row["dst_ip"],
                row["packet_size"],
                row["risk"]
            ), tags=(tag,))

        tree.tag_configure("red", background="#ff4d4d")
        tree.tag_configure("yellow", background="#e6c300")
        tree.tag_configure("green", background="#33cc33")

        if not df.empty:
            latest = df.iloc[-1]

            if latest["risk"] == "Anomaly":
                if last_alert_time != latest["time"]:
                    last_alert_time = latest["time"]
                    alert_label.config(text=f"⚠ Anomaly detected from {latest['src_ip']}")
            else:
                alert_label.config(text="")

        # GRAPH 1
        ax1.clear()
        ax1.set_facecolor("#1e1e1e")
        ax1.bar(["Normal", "Suspicious", "Anomaly"], [normal, suspicious, anomaly])
        ax1.set_title("Traffic Classification", color="white")
        ax1.tick_params(colors='white')

        # GRAPH 2
        ax2.clear()
        ax2.set_facecolor("#1e1e1e")
        if not df.empty:
            df_sorted = df.sort_values("time")
            counts = df_sorted.groupby(pd.Grouper(key="time", freq="5s")).size()
            ax2.plot(counts.index, counts.values)
        ax2.set_title("Traffic Over Time", color="white")
        ax2.tick_params(colors='white')

        # GRAPH 3
        ax3.clear()
        ax3.set_facecolor("#1e1e1e")
        if not df.empty:
            top = df["src_ip"].value_counts().head(5)
            ax3.bar(top.index, top.values)
        ax3.set_title("Top Talkers", color="white")
        ax3.tick_params(colors='white')

        canvas.draw()

    except Exception as e:
        print("GUI Error:", e)

    root.after(2000, update)

update()
root.mainloop()