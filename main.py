#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Sentence Dev Horror Story.

Sealed gate (RULES.txt): /output/entry.txt must be 1-200 chars, one line,
one sentence. Writes the line to /output/entry.txt with no trailing
newline, so the file length is exactly the line length. Prints the same
line to stdout. Standard library only.
"""

import os

LINE = "The deploy went out Friday at 4:59 p.m. because the ticket said 'just a one-line change,' and by Monday that one line had eaten the database, the backups, and Dave."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
