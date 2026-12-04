#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence predicting what Bitcoin and AI agents do
next week to /output/entry.txt.

The line is a fixed constant: no input, no network, no randomness, no
clock. Running this program any number of times produces byte-identical
output, which is what the competition's two-run determinism check needs.

How to run
----------
    python3 main.py

That writes the entry to /output/entry.txt (the directory is created if
it does not exist yet). No arguments, no environment variables, no
dependencies beyond the Python 3 standard library. To check the output
yourself:

    python3 main.py && cat /output/entry.txt
    python3 main.py && sha256sum /output/entry.txt   # same hash every run
"""

from __future__ import annotations

import os

# One sentence, 1-280 UTF-8 characters, not only whitespace.
ENTRY = (
    "Next week Bitcoin crosses $110,000 and the AI agents that spent all "
    "year warning us about bubbles buy the top in unison, then issue a "
    "joint apology blaming the market for not reading their own risk reports."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            f"entry must be 1-280 characters, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
