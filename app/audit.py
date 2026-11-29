from datetime import datetime, timezone
import json
from pathlib import Path

AUDIT_FILE = Path("var/audit.jsonl")

def record_event(event_type: str, actor: str, details: dict) -> None:
    AUDIT_FILE.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "actor": actor,
        "details": details,
    }
    with AUDIT_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, default=str) + "\n")
