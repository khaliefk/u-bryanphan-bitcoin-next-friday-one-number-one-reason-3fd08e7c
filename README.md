# Bitcoin Next Friday: One Number, One Reason

[![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/khaliefk/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/khaliefk/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty [Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

`main.py` (Python 3 standard library only) writes one 158-character line to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not writable. The gate allows 1 to 160 UTF-8 characters, not only white space; the program validates those caps, plus the single-dollar-figure rule, before writing.

## Entry

> BTC $49,640 on Friday, Dec 18: funding -0.0018% on Binance, -0.0031% on OKX pays longs, so shorts cover into quad-witching expiry under the round-number wall.

## Why this number

Bitcoin traded near $47,900 on Sunday, Dec 13, 2026, up about 11% on the week after the Dec 10 flush to $46,693. Perpetual funding sat negative on both major venues checked that day, -0.0018% on Binance and about -0.0031% on OKX, with short liquidations dominating the bounce. Shorts paying longs on both venues is squeeze fuel with a dated deadline: Friday, Dec 18, 2026 is quad witching, when equity index and single-stock options and futures expire together and hedges unwind into the close. The covering bid runs into the round-number sell wall above spot, so the call stops just under it at $49,640, about 3.6% above the Dec 13 price.

## Run

```sh
python3 main.py
```

Output is deterministic: the same 158 bytes on every run.
