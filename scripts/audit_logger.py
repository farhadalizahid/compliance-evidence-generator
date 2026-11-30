import getpass
import json
import os
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_FILE = os.path.join(BASE_DIR, "logs", "audit.log")


def log_event(action, status="INFO", details=""):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user": getpass.getuser(),
        "action": action,
        "status": status,
        "details": details,
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


if __name__ == "__main__":
    log_event("sample_login", "INFO", "Sample user login")
    log_event("sample_config_change", "WARN", "Sample config modified")
    print("Sample audit events written to", LOG_FILE)
