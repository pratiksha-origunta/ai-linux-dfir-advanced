def map_event(event):
    if "ssh" in event:
        return "T1110 - Brute Force"
    if "sudo" in event:
        return "T1548 - Privilege Escalation"
    return "Unknown"