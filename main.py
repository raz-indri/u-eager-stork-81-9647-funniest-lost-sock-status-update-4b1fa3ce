#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun entry.

Writes a single status update (<=120 chars) in the voice of a lost sock
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = "Current location: the roof. A crow is wearing my partner. I have questions and no feet to run with."


def main() -> None:
    # The gate requires 1-120 characters of non-whitespace text.
    assert 1 <= len(ENTRY.strip()) <= 120, "entry must be 1-120 chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
