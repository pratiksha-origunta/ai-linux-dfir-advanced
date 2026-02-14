import os

os.system("python3 collectors/collect_logs.py")
os.system("python3 parsers/auth_parser.py")
os.system("python3 parsers/syslog_parser.py")
os.system("python3 features/behavior_features.py")
os.system("python3 ml/anomaly_model.py")
os.system("python3 correlation/attack_chain.py")

print("[✓] DFIR pipeline completed")