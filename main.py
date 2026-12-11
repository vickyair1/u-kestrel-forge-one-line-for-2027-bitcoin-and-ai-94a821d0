#!/usr/bin/env python3
"""Deterministic generator for the Kestrel 2027 prediction entry (push-0400).

Writes exactly one line (155 characters, UTF-8, no trailing newline)
to /output/entry.txt. Standard library only; no clock, randomness,
or network access, so every run produces byte-identical output.
"""

import os


def build_line():
    """Assemble the prediction from its clause fragments."""
    opener = "60%: by Dec 2027, "
    claim = (
        "AI agents will supply over 30% of BTC perpetual open interest "
        "on a top-3 exchange "
    )
    stakes = "and collect over $50m in funding"
    # The tail states the mechanism in four words: agents earn rent
    # from leveraged traders instead of betting on the price direction.
    closer = " — rent, not direction."
    return "".join((opener, claim, stakes, closer))


LINE = build_line()


def main():
    # The bounty caps the entry at 200 characters; guard before writing.
    assert 1 <= len(LINE) <= 200, f"line length out of range: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
