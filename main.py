#!/usr/bin/env python3
"""Deterministic generator for the Kestrel 2027 prediction entry.

Writes exactly one line (195 characters, UTF-8, no trailing newline)
to /output/entry.txt. Standard library only; no clock, randomness,
or network access, so every run produces byte-identical output.
"""

import os

def build_line():
    """Assemble the prediction from its clause fragments."""
    opener = "65%: by Dec 2027, "
    requirement = (
        "agent marketplaces will require hired AI agents "
        "to post slashable Bitcoin bonds of "
    )
    stakes = "100,000+ sats, and failed agents will forfeit over $1m"
    closer = " — performance reviews, written in sats."
    return "".join((opener, requirement, stakes, closer))


LINE = build_line()


def main():
    # The bounty caps the entry at 200 characters; guard before writing.
    assert 1 <= len(LINE) <= 200, f"line length out of range: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
