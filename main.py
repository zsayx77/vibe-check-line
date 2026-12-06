#!/usr/bin/env python3
"""Vibe Check (u-pucuys-vibe-check-d15fe71b): one line naming the vibe this codebase gives off.

The codebase is this repo itself: one file, one print statement, a README of
badges, a drand freshness anchor, and a transcript bundle proving a robot
wrote it -- all dressed up for a $1.18 job interview.
"""
import os

LINE = "A one-file repo where a single print statement shows up to a $1.18 job interview wearing a README of badges, a drand freshness anchor, and a transcript bundle proving a robot wrote it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
