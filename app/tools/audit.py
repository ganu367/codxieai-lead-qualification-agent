import json
from pathlib import Path
from datetime import datetime, timezone


class AuditLogger:

    def __init__(self, log_file="logs/lead_audit.jsonl"):

        self.log_file = Path(log_file)
        self.log_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    def log_event(self, event_type, lead_id, details):

        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "lead_id": lead_id,
            "details": details
        }

        with self.log_file.open("a", encoding="utf-8") as file:
            file.write(json.dumps(event) + "\n")