"""Regenerate data/events-2027.json from data/events-2027.csv."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(root / "data" / "events-2027.csv", newline="", encoding="utf-8")))
rows.sort(key=lambda r: (r["start_date"], r["name"]))
(root / "data" / "events-2027.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {len(rows)} events")
