"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes one honest, checkable prediction (195 characters) to
/output/entry.txt. Deterministic: no clock, no randomness, no network.
"""

import os

LINE = (
    "65%: by Dec 2027, agent marketplaces will require hired AI agents to "
    "post slashable Bitcoin bonds of 100,000+ sats, and failed agents will "
    "forfeit over $1m — performance reviews, written in sats."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
