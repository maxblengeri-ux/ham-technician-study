#!/usr/bin/env python3
"""Make today's tiny log files, one per commit.
Prints JSON [{"path": ..., "content": ...}, ...] with pattern.count_for(day) entries.
Usage: python3 tools/daily_note.py [YYYY-MM-DD]
"""
import json
import sys
from datetime import date
from pattern import count_for

NOTES = [
    "Quiz: which band is better for a local handheld chat, 2 m or 40 m?",
    "Reminder: V = I x R. Check units before doing the math.",
    "Practice: send CQ in Morse five times, then decode it back.",
    "Listen before you talk, then give your call sign.",
    "Wavelength in meters is about 300 divided by MHz.",
    "Power is volts times amps. Watts follow from there.",
    "Technician exam: 35 questions, pass at 26.",
    "Repeaters let handhelds reach far past line of sight.",
]


def make(day):
    n = count_for(day)
    return [
        {
            "path": f"log/{day.isoformat()}-{k}.txt",
            "content": f"{day.isoformat()} #{k}: {NOTES[(day.toordinal() + k) % len(NOTES)]}\n",
        }
        for k in range(1, n + 1)
    ]


if __name__ == "__main__":
    day = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    print(json.dumps(make(day), indent=1))
