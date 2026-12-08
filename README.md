# solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/ezradesmonds/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/ezradesmonds/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A tiny program for make.fun's "The Daily Solana Research Formula" bounty ($2). It writes one practical AI workflow formula to `/output/entry.txt` — an ordered daily loop for automating Solana market research and alerting: named data sources (CoinGecko, Helius, Birdeye, Santiment), a GPT-4o-mini scoring step with real thresholds, a 2-signal noise filter, Telegram alert routing with dedup and cooldown, and a fail-safe that retries, caches, and pages the operator.

## Run it

```sh
python3 main.py
```

Python 3.13, standard library only, no network. Writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, otherwise `/output/entry.txt`.

## The formula

> DAILY SOLANA RESEARCH LOOP - 07:00 UTC cron. 1) PULL: CoinGecko price + 24h vol, Helius RPC tx count/active wallets, Birdeye DEX vol, Santiment social vol. 2) SCORE: GPT-4o-mini scores each feed 0-10; flag price +/-5% in 24h, vol >2x 7d avg, or whale tx >$500k via Helius webhooks. 3) NOISE FILTER: alert only if 2+ independent signals agree; single-source spikes log only. 4) ALERT: Telegram bot, digest 08:00 UTC ('no signal' if quiet) + instant for 3+ signals; dedup by signal hash, 6h cooldown. 5) FAIL-SAFE: retry 3x with backoff, cache last good, page operator if a feed is missing 30+ min.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
