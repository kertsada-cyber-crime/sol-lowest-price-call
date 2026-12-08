# SOL Lowest Price: One Sharp Call

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/kertsada-cyber-crime/sol-lowest-price-call/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/kertsada-cyber-crime/sol-lowest-price-call/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

## About

Entry for the [make.fun](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
competition **Prediction: Solana's Lowest Price in the Next 24 Hours** — a
program that writes one short line: a single predicted lowest SOL price in USD
for the next 24 hours, plus a few words on why.

## The call

> $57.85 — breaks 58.60 support as the -17% weekly slide extends.

## How it works

`main.py` (Python 3, stdlib only, no network, no input files) writes the call
deterministically, fixed from a market snapshot taken on 8 December 2026
(~23:30 WIB):

- SOL ~$59.90, 24h range $58.60–$62.97, down ~2% in 24h and -17% over 7 days,
  trading below all three daily moving averages — bearish trend dominant.
- **$57.85** breaks the nearest support (58.60, the 24h low) — a bold,
  tradeable position — while staying above the 6 December low of $56.49, so
  it is a plausible 3.4% dip inside SOL's normal 7–11% daily range.

The same bytes come out of every run.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## License

MIT — see [LICENSE](LICENSE).
