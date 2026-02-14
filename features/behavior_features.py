import pandas as pd

df = pd.read_csv("data/processed/auth_events.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df = df.sort_values(["ip", "timestamp"])

df["gap"] = df.groupby("ip")["timestamp"].diff().dt.total_seconds()

features = df.groupby("ip").agg(
    attempts=("event", "count"),
    avg_gap=("gap", "mean")
).fillna(0)

features.to_csv("data/processed/behavior_features.csv")
print("[+] Behavioral features created")