#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt: people and their AI helpers build things,
enter them in prize contests, everyone watches the scores
together, and the best ones win real money.
"""

import os

ENTRY = (
    "Grandma, picture a village fair: people and their AI helpers "
    "build clever little inventions, enter them in prize contests, "
    "and everyone watches the scores together \u2014 the best ones "
    "win real money. Like a bake-off, dear, except the ovens do "
    "the baking!"
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what we wrote: the gate counts every character,
    # so the file must hold exactly this text, no trailing newline.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch in /output/entry.txt"


if __name__ == "__main__":
    main()
