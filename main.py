#!/usr/bin/env python3
"""Write the Daily Solana Research Formula to /output/entry.txt.

make.fun bounty: The Daily Solana Research Formula
(u-cukimbekk-the-daily-solana-research-formula-6210d10f).
Standard library only, no network. Output must be UTF-8, 1-600 chars.
"""

import os

FORMULA = (
    "DAILY SOLANA RESEARCH LOOP - 07:00 UTC cron. "
    "1) PULL: CoinGecko price + 24h vol, Helius RPC tx count/active "
    "wallets, Birdeye DEX vol, Santiment social vol. "
    "2) SCORE: GPT-4o-mini scores each feed 0-10; flag price +/-5% in 24h, "
    "vol >2x 7d avg, or whale tx >$500k via Helius webhooks. "
    "3) NOISE FILTER: alert only if 2+ independent signals agree; "
    "single-source spikes log only. "
    "4) ALERT: Telegram bot, digest 08:00 UTC ('no signal' if quiet) + "
    "instant for 3+ signals; dedup by signal hash, 6h cooldown. "
    "5) FAIL-SAFE: retry 3x with backoff, cache last good, page "
    "operator if a feed is missing 30+ min."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote {len(FORMULA)} chars to {path}")


if __name__ == "__main__":
    main()
