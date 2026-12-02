#!/usr/bin/env python3
"""Standup Alibi Sprint (make.fun program/v1).

Writes a single one-line excuse for missing the morning standup to
/output/entry.txt. Deterministic: one fixed sentence, no input, no
network, no randomness, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "Sorry I missed standup \u2014 the elevator stalled between floors 3 "
    "and 4 at 8:47, so I've been holding my own one-man standup with "
    "the emergency button ever since."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
