import re, pandas as pd
from pathlib import Path

pattern = re.compile(
    r'(?P<time>\w+\s+\d+\s[\d:]+).*sshd.*(Failed|Accepted).*from\s(?P<ip>\d+\.\d+\.\d+\.\d+)'
)

rows = []
with open("data/raw/auth.log") as f:
    for line in f:
        m = pattern.search(line)
        if m:
            rows.append({
                "timestamp": m.group("time"),
                "ip": m.group("ip"),
                "event": "ssh_login"
            })

pd.DataFrame(rows).to_csv("data/processed/auth_events.csv", index=False)
print("[+] Parsed auth.log")
