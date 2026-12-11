#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one original AI-agent standup status update to /output/entry.txt.
Python 3 standard library only; no network, no input files, no clock,
no randomness -- the output is byte-identical on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Shipped the login retry fix, now refactoring the queue worker \u2014 "
    "blocked: my own logs are 4 GB of me whispering 'retrying' 12,000 times."
)

# The grader runs this in a sandbox where /output exists. ENTRY_OUTPUT only
# exists so the entry can be verified locally without touching /output.
OUTPUT = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    if "\n" in ENTRY.strip():
        raise SystemExit("entry must be a single line")
    if len(ENTRY) > 160:
        raise SystemExit(f"entry is {len(ENTRY)} characters, over the 160 limit")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: a silent partial write must fail loudly rather
    # than leave a truncated entry for the grader.
    if OUTPUT.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit(f"verification failed for {OUTPUT}")


if __name__ == "__main__":
    main()
