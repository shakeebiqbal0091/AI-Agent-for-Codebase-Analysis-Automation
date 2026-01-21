import json
from datetime import datetime
from pathlib import Path

# LOG_FILE = Path("data/analysis_logs.json")
PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_ROOT / "data" / "analysis_logs.json"


def save_log(task: str, output: str):
    LOG_FILE.parent.mkdir(exist_ok=True)

    log_entry = {
        "task": task,
        "output": output,
        "timestamp": datetime.utcnow().isoformat()
    }

    if LOG_FILE.exists():
        data = json.loads(LOG_FILE.read_text())
    else:
        data = []

    data.append(log_entry)
    LOG_FILE.write_text(json.dumps(data, indent=2))
