#!/usr/bin/env python3
"""Write the one-line Bitcoin price call for Friday, Dec 18, 2026.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 160 characters, not only white space.

The call, grounded in the market as of Monday, Dec 14, 2026: BTC
traded near 47,600 USD after a roughly 62% fall from its record,
with the Fear and Greed Index at 7 yet about 70% of accounts long.
US spot ETFs took in 571m USD in the week of Dec 7-11, ending six
weeks of outflows, but sold 197m USD on the Friday and December
stayed 804m USD net negative, so the bid looked fragile. Against
that, the Bank of England, the ECB and the Bank of Japan were all
expected to hike 25bp on Thursday Dec 17 or Friday Dec 18, a week
after the Fed raised to 4.00-4.25% and pencilled in two more hikes
for 2027. Three hikes in two days tighten global liquidity right
into Friday's quad-witching close, and a market that is 70% long
has more to cut than to add. The call sits 2.5% under spot, at the
46,300-46,500 support shelf, rather than chasing a squeeze on
near-zero funding.
"""

import os
import re
import sys

ENTRY = (
    "BTC $46,420 on Friday, Dec 18: the BoE, ECB and BoJ are all "
    "expected to hike 25bp on Thursday or Friday, tightening "
    "liquidity on a market 70% long."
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
