#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry program.

Writes a single cat complaint (1-140 chars) to /output/entry.txt.
Pure Python standard library only; deterministic output.
"""

import os

LINE = "You work from home now, so I moved my 3 a.m. zoomies to your 9 a.m. meeting — consider it team building."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
