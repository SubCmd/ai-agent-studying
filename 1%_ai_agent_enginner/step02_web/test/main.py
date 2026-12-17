import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "runs.jsonl"

LOG_DIR.mkdir(parents=True, exist_ok=True)


def append_log(path, record):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_logs(path):
    path = Path(path)

    if not path.exists():
        return []

    logs = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            try:
                logs.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    return logs


append_log(LOG_FILE, {"prompt": "summarize", "tokens": 120})
append_log(LOG_FILE, {"prompt": "translate", "tokens": 40})

print(read_logs(LOG_FILE))