import json
from pathlib import Path

data = json.loads(Path("data/verses.json").read_text(encoding="utf-8"))
print(f"Loaded {len(data)} verse records")