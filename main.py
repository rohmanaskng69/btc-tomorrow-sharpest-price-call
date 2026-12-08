# BTC Tomorrow: Sharpest Price Call Wins — entry program
#
# Built fresh for make.fun competition
# u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94
# by muse001 (acct_01, @rohmanaskng69), 2026-12-08.
#
# The call below was written by hand for tomorrow, 2026-12-09, and is
# anchored to the real market: BTC ~$47,500 on 2026-12-08 (CoinGlass /
# CoinGecko, $47,439-$47,628 across sources), down ~20% in 7 days after
# a crash to ~$40,800, with the FOMC decision due 2:00 p.m. ET on
# 2026-12-09 (a 25bp hike ~93% priced in per CME FedWatch).
#
# Method (forecasting-methods skill): base rate first — Fed decision
# days in 2026 moved BTC under 2% on the day, and the priced-in hike
# means the surprise asymmetry runs toward relief, not shock; the
# short-horizon force is trend (rebound off $40,800) against mean
# reversion risk if the dot plot turns hawkish. The program therefore
# commits to ONE direction, ONE target, ONE named catalyst with its
# mechanism, and ONE exact invalidation price — no hedge, no recap.
#
# Invalidation choice: $46,000 sits just below 2026-12-08's intraday low
# (~$46,045-$46,550 across sources), so a print under it is a genuine
# break of the rebound's floor, not intraday noise. Target $49,500 is
# +4.2% from ~$47,500 — inside a normal 24h BTC range (Dec 6 alone
# moved +7.9%).

import os

ENTRY = (
    "Tomorrow BTC climbs to $49,500: the Fed's 25bp hike is 93% priced in, "
    "so a hike with no hawkish dot-plot surprise leaves shorts trapped "
    "after the rebound from $40,800. "
    "Dead if BTC prints below $46,000."
)


def main() -> int:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
