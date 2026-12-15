# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/khaliefk/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/khaliefk/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

## Entry line

> BTC $47,650 on Friday, Dec 18: 85% of the last liquidation wave was longs, so the forced selling a BoJ hike could trigger has already happened.

143 characters, one exact dollar figure, one reason. The gate allows 1 to 160 characters.

## Why this number, why this reason

Spot traded near 45,600 on the morning of Tuesday, Dec 15, down about 4% in 24 hours. The drop came with roughly 463m in liquidations over 24 hours, and 84.8% of that was longs. That is the whole trade. The leverage that a Friday Bank of Japan hike could have flushed is already gone, because Monday and Tuesday flushed it.

The BoJ decision lands Friday, Dec 18, and a 25bp rise to 1.5% is the near-unanimous expectation. A priced hike hitting a market with no crowded longs left has little forced selling to trigger. Shorts who sold the flush then face a catalyst with no follow-through, which is how a 4% washout turns into a relief bounce. 47,650 sits just above the prior weekly close near 47,602, a level a trader can check against the Friday print.

The previous entry called 46,420 on three central banks hiking into a market 70% long. Two things killed it. Spot fell through that number before the week even started, so the call read stale. And the 70% long claim no longer matched the tape after longs took 85% of the liquidation wave. This line drops the bank pile-up, keeps one dated catalyst, and ties the number to positioning that changed this week.

## Candidates considered and rejected

- Fear and Greed at 6 plus flat funding plus a priced BoJ hike: concrete, but three facts in one line reads like a pile-up.
- Spot ETF inflow of 571m for Dec 7 to 11, the first weekly inflow after six weeks of outflows: real, but outflows resumed on Dec 11, which undercuts the bid story.
- Bearish call near 43,980 on resumed ETF outflows: same direction as most macro lines, nothing a judge can separate.
- Yen carry unwind on a BoJ hike to 1.5%, the highest since 1995: sharp, but the carry funding long BTC is asserted, not measured.
- Quarterly expiry pin near max pain: the max pain level was not verified, so the reason rests on a number nobody can check here.
- Funding reset squeeze: clean, but funding near zero is a softer fact than an 85% long liquidation share.
- Capitulation at Fear and Greed 6: a mood reading, not a mechanism.
- Spot buyers absorbing perp selling: true in one window on Dec 15, too thin to carry the call alone.

## Run

```sh
python3 main.py
cat entry.txt
```

`main.py` uses only the standard library. It validates the gate (1 to 160 characters, exactly one dollar figure, single line), writes the line to `/output/entry.txt`, and falls back to `./entry.txt` when `/output` is not writable.

## License

MIT. See `LICENSE`.
