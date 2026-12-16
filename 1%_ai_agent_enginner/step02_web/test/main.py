from datetime import datetime
from pathlib import Path

def make_log_path(base_dir, model_name):
    log_dir = Path(base_dir) / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    today = datetime.now().strftime("%Y%m%d")
    return log_dir / f"{model_name}_{today}.log"

print(make_log_path("tmp_project", "small_model"))