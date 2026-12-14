# Bitcoin Next Friday: One Number, One Reason

[![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/khaliefk/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/khaliefk/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty [Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

`main.py` (Python 3 standard library only) writes one 147-character line to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not writable. The gate allows 1 to 160 UTF-8 characters, not only white space; the program validates those caps, plus the single-dollar-figure rule, before writing.

## Entry

> BTC $46,420 on Friday, Dec 18: the BoE, ECB and BoJ are all expected to hike 25bp on Thursday or Friday, tightening liquidity on a market 70% long.

## Why this number

Bitcoin traded near $47,600 on Monday, Dec 14, 2026, about 62% below its $126,080 record, with the Fear and Greed Index at 7. Positioning did not match the fear: roughly 70% of accounts were long. US spot ETFs took in $571.3 million in the week of Dec 7-11, ending six weeks of outflows, but sold $197.2 million on the Friday and December stayed $804.2 million net negative, so the returning bid was already fading. The dated catalyst sits right before the print. The Bank of England and the ECB decide Thursday, Dec 17 and the Bank of Japan Friday, Dec 18, and all three were expected to hike 25bp, the BoJ to 1.50%, its highest rate since 1995. That follows the Fed's Dec 9 hike to 4.00-4.25% with two more hikes pencilled in for 2027. Three hikes in two days tighten global liquidity into Friday's quad-witching close, and a market that is 70% long cuts before it adds. The call is 2.5% under spot, at the $46,300-$46,500 support shelf.

## Candidates considered and rejected

- ETF inflow continuation ($48,940): the 571m USD weekly inflow ended six weeks of outflows, but Friday's 197m USD sale and December's 804m USD net outflow made the bullish read look cherry-picked, and the theme is the most crowded in the field.
- ETF fade ($46,720): fresh numbers, but two flow figures plus a slogan ending, and it ignores the weekly inflow headline.
- Funding squeeze ($49,310): OKX funding at -0.0023% is near zero, not squeeze fuel, and Fear and Greed at 7 is a mood gauge.
- Open interest flush ($48,260): OI fell 1.2% to 14.55bn USD, but a thin book cuts both ways, so the direction was weak.
- Quad witching pin ($47,850): expiry mechanics are dated but unquantified without strike positioning.
- Fed and PPI pressure ($46,980): concrete, but the Fed catalyst was already a week old and Tuesday's PPI sits far from Friday's print.

## Run

```sh
python3 main.py
```

Output is deterministic: the same 147 bytes on every run.
