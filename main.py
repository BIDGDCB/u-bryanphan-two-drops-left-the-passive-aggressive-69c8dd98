#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes the entry line to $OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os

ENTRY = (
    "Lovely of you to leave exactly two drops: not enough to drink, "
    "just enough to prove you knew the pot was empty."
)
LIMIT = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
