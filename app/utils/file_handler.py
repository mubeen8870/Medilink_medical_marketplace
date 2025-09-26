from pathlib import Path
import json
from typing import Any

def ensure_file(file_path: Path | str, default=None) -> Path:
    p = Path(file_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        with open(p, "w", encoding="utf-8") as f:
            json.dump(default if default is not None else [], f, indent=4)
    return p

def read_json(file_path: Path | str, default=None) -> Any:
    p = ensure_file(file_path, default if default is not None else [])
    try:
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, ValueError):
        # if file corrupted or empty, rewrite with default and return default
        with open(p, "w", encoding="utf-8") as f:
            json.dump(default if default is not None else [], f, indent=4)
        return default if default is not None else []

def write_json(file_path: Path | str, data) -> None:
    p = ensure_file(file_path, data if data is not None else [])
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
