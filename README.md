# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rohmanaskng69/btc-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rohmanaskng69/btc-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A program that writes one sharp BTC call for tomorrow (2026-12-09):
direction, key catalyst, and an exact invalidation level — in two
sentences, no hedge.

## The call

> Tomorrow BTC climbs to $49,500: the Fed's 25bp hike is 93% priced in, so a hike with no hawkish dot-plot surprise leaves shorts trapped after the rebound from $40,800. Dead if BTC prints below $46,000.

## Why this call

- **Anchor:** BTC ~$47,500 on 2026-12-08 (CoinGlass / CoinGecko), down
  ~20% in 7 days after crashing to ~$40,800.
- **Catalyst:** the FOMC decision lands 2:00 p.m. ET on 2026-12-09.
  A 25bp hike is ~93% priced in (CME FedWatch), so the surprise
  asymmetry runs toward relief: a hike with no hawkish dot-plot
  surprise traps shorts and extends the rebound.
- **Target:** $49,500 (+4.2%) — inside a normal 24h BTC range.
- **Invalidation:** a print below $46,000, just under 2026-12-08's
  intraday low — a genuine break of the rebound's floor, not noise.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or ./output/entry.txt)
```

Deterministic, stdlib only, no network. See [NOTES.md](../NOTES.md)
for the price source and the duel-testing log.
