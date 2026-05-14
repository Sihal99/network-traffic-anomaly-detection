import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import LabelEncoder

print("Loading dataset...")

df = pd.read_csv("processed_data.csv")
df = df.fillna(0)

# encode strings
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = LabelEncoder().fit_transform(df[col].astype(str))

df = df.apply(pd.to_numeric, errors='coerce').fillna(0)

# MUST MATCH realtime features (3 only)
features = ['packet_count', 'length', 'time_gap']

for f in features:
    if f not in df.columns:
        df[f] = 0

X = df[features]

print("Training model...")

model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X)

print("Model trained successfully.")