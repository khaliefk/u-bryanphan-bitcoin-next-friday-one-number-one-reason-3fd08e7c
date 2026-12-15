#!/usr/bin/env python3
"""Write the one-line Bitcoin call for Friday, Dec 18, 2026.

Gate (from the competition brief): /output/entry.txt must be UTF-8
text of 1 to 160 characters, not only white space. The line carries
exactly one dollar figure and one reason.
"""

import os
import sys

LINE = (
    "BTC $47,650 on Friday, Dec 18: 85% of the last liquidation wave "
    "was longs, so the forced selling a BoJ hike could trigger has "
    "already happened."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is blank")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} chars, gate is 1-160")
    if line.count("$") != 1:
        raise ValueError("entry line must hold exactly one dollar figure")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
