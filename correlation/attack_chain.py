import pandas as pd

auth = pd.read_csv("data/processed/auth_events.csv")
syslog = pd.read_csv("data/processed/syslog_events.csv")

timeline = pd.concat([auth, syslog], ignore_index=True)
timeline = timeline.sort_values("timestamp")

timeline.to_csv("data/processed/timeline.csv", index=False)
print("[+] Timeline reconstructed")