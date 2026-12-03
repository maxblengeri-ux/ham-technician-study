#!/usr/bin/env python3
"""ASCII preview of the planned chart. Usage: python3 tools/preview.py [weeks]"""
import sys
from datetime import timedelta
from pattern import START, count_for

weeks = int(sys.argv[1]) if len(sys.argv) > 1 else 24
shade = {0: " ", 1: ".", 2: ":"}
for row in range(7):
    line = []
    for w in range(weeks):
        d = START + timedelta(days=7 * w + row)
        n = count_for(d)
        line.append(shade.get(n, "#"))
    print(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"][row], "".join(line))
