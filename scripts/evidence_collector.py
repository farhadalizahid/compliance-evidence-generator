import os
import re
import stat
import subprocess
from datetime import datetime, timezone

import yaml
from audit_logger import log_event

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_FILE = os.path.join(BASE_DIR, "config", "compliance_config.yaml")


def load_config():
    with open(CONFIG_FILE) as f:
        return yaml.safe_load(f)


def run_check(check):
    kind = check["type"]
    try:
        if kind == "file_exists":
            ok = os.path.exists(check["file"])
            evidence = f"{check['file']} {'exists' if ok else 'missing'}"
        elif kind == "file_permission":
            mode = stat.S_IMODE(os.stat(check["file"]).st_mode)
            ok = (mode & ~int(check["max_mode"], 8)) == 0
            evidence = f"mode={oct(mode)}, allowed max={check['max_mode']}"
        elif kind == "file_contains":
            with open(check["file"]) as f:
                ok = re.search(check["pattern"], f.read(), re.MULTILINE) is not None
            evidence = f"pattern {'found' if ok else 'not found'} in {check['file']}"
        elif kind == "command":
            r = subprocess.run(check["command"], shell=True,
                               capture_output=True, text=True, timeout=10)
            ok = r.returncode == 0
            evidence = (r.stdout.strip() or r.stderr.strip() or f"exit code {r.returncode}")[:200]
        else:
            raise ValueError(f"Unknown check type: {kind}")
        status = "PASS" if ok else "FAIL"
    except Exception as e:
        status, evidence = "ERROR", str(e)

    return {
        "id": check["id"],
        "name": check["name"],
        "status": status,
        "evidence": evidence,
        "collected_at": datetime.now(timezone.utc).isoformat(),
    }


def collect_all(config):
    results = []
    for check in config["checks"]:
        result = run_check(check)
        log_event(f"check_{result['id']}", result["status"], result["evidence"])
        results.append(result)
    return results
