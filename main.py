#!/usr/bin/env python3
"""Write the one-line Bitcoin price call for Friday, Dec 18, 2026.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 160 characters, not only white space. The entry names one exact
BTC/USD figure for next Friday and the single reason behind it:
funding is negative on both Binance (-0.0018%) and OKX (-0.0031%),
so shorts pay longs and cover into the Friday quad-witching expiry,
with the covering bid stopping under the round-number wall.
"""

import os
import re
import sys

ENTRY = (
    "BTC $49,640 on Friday, Dec 18: funding -0.0018% on Binance, "
    "-0.0031% on OKX pays longs, so shorts cover into quad-witching "
    "expiry under the round-number wall."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    # Exactly one dollar figure in the whole line: the dated call.
    if len(re.findall(r"\$", text)) != 1:
        raise ValueError("entry must carry exactly one dollar figure")
    if not re.match(r"^BTC \$\d{1,3}(,\d{3})+ on Friday, Dec 18: ", text):
        raise ValueError("entry must open with one exact BTC price and date")


def main() -> int:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as fh:
            fh.write(data)
        path = "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "wb") as fh:
            fh.write(data)
        path = "./entry.txt"
    print(f"{path}: {len(ENTRY)} chars, {len(data)} bytes")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
