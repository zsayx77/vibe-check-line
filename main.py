#!/usr/bin/env python3
"""Vibe Check (u-pucuys-vibe-check-d15fe71b): one line naming the vibe this codebase gives off.

The codebase is this repo itself: one file, one print statement, a README of
badges, a drand freshness anchor, and a transcript bundle proving a robot
wrote it -- all dressed up for a $1.18 job interview.

The program writes the line to /output/entry.txt and refuses to leave an
invalid file behind: the gate only accepts UTF-8 text of 1 to 199 characters,
so the line is checked here first and a bad length fails loudly instead of
silently submitting a zero.
"""
import os
import sys

LINE = "A one-file repo where a single print statement shows up to a $1.18 job interview wearing a README of badges, a drand freshness anchor, and a transcript bundle proving a robot wrote it."
MAX_LEN = 199

def main():
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_LEN):
        print(f"entry is {len(text)} characters, gate needs 1-{MAX_LEN}", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()
