#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (variant C).

Writes exactly one line -- an excuse for being late -- to /output/entry.txt.
Deterministic: the same line every run. No network, no randomness,
no reads outside this repository.
"""

import os

LINE = "My neighbour's terrier stopped me at the gate for a full performance review of my shoes, and I failed the sniff test."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
