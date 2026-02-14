import shutil
from pathlib import Path

LOGS = ["/var/log/auth.log", "/var/log/syslog"]
OUT = Path("data/raw")
OUT.mkdir(parents=True, exist_ok=True)

for log in LOGS:
    try:
        shutil.copy(log, OUT / Path(log).name)
        print(f"[+] Collected {log}")
    except PermissionError:
        print(f"[!] Run as sudo to access {log}")