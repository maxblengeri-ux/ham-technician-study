#!/usr/bin/env python3
"""How many tiny commits a given day gets.

Paints "MAX . B" in the contribution chart (Mon-Fri rows), starting the week of
2026-12-06, with light random filler everywhere else.
Usage: python3 tools/pattern.py [YYYY-MM-DD]   (default: today)
"""
import sys
import zlib
from datetime import date, timedelta

START = date(2026, 12, 6)  # a Sunday: the first painted column
TEXT = "MAX . B"
FONT = {
    "M": ["X...X", "XX.XX", "X.X.X", "X...X", "X...X"],
    "A": [".XXX.", "X...X", "XXXXX", "X...X", "X...X"],
    "X": ["X...X", ".X.X.", "..X..", ".X.X.", "X...X"],
    "B": ["XXXX.", "X...X", "XXXX.", "X...X", "XXXX."],
    ".": [".", ".", ".", ".", "X"],
    " ": ["", "", "", "", ""],
}
INK = 5  # commits for a painted square


def pixels():
    """Set of (week, row) squares to paint. Row 0 is Sunday, 1-5 is Mon-Fri."""
    out, col = set(), 0
    for ch in TEXT:
        for r, line in enumerate(FONT[ch]):
            for c, v in enumerate(line):
                if v == "X":
                    out.add((col + c, r + 1))
        col += max(len(line) for line in FONT[ch]) + 1  # glyph width plus a gap
    return out


PAINT = pixels()
WIDTH = max(w for w, _ in PAINT) + 1


def count_for(d):
    if d < START:
        return 1
    week = (d - START).days // 7
    row = (d.weekday() + 1) % 7
    if (week, row) in PAINT:
        return INK
    h = zlib.crc32(d.isoformat().encode()) % 100
    inside = week < WIDTH and 1 <= row <= 5
    if h < 45:
        return 0
    if h < 85 or inside:
        return 1
    return 2


if __name__ == "__main__":
    day = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    print(count_for(day))
