#!/usr/bin/env python3
"""Fold old log/*.txt files into one monthly archive so the repo stays tidy.
Run it in a local copy of the repo. Prints JSON {"archive": {path: content}, "delete": [paths]}.
Commits already made keep counting on the chart, so deleting the files is safe.
Usage: python3 tools/cleanup.py REPO_DIR [DAYS_TO_KEEP=14]
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

repo = Path(sys.argv[1])
keep = int(sys.argv[2]) if len(sys.argv) > 2 else 14
cutoff = date.today() - timedelta(days=keep)
archive, delete = {}, []
for f in sorted((repo / "log").glob("*.txt")):
    day = date.fromisoformat(f.name[:10])
    if day < cutoff:
        key = f"log/archive/{day:%Y-%m}.md"
        archive[key] = archive.get(key, f"# Study log {day:%Y-%m}\n\n") + "- " + f.read_text()
        delete.append(f"log/{f.name}")
print(json.dumps({"archive": archive, "delete": delete}, indent=1))
