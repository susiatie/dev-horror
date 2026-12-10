#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one line to /output/entry.txt, no trailing newline.
Gate: entry.txt holds 1-200 chars on a single line."""
from pathlib import Path

ENTRY = "The deploy went out Friday at 4:59 p.m. because the ticket said 'just a one-line change,' and by Monday that one line had eaten the database, the backups, and Dave."

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
