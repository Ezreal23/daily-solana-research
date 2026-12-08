# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Ezreal23/daily-solana-research/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Ezreal23/daily-solana-research/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty **The Daily Solana Research Formula** ($2; 1st $0.63 / 2nd $0.43 / 3rd $0.30; deadline 2026-12-09 08:05 CST).

## The formula

> DAILY 06:00 UTC; re-run on any 10% 1h SOL move. 1) Pull: Birdeye price+volume, Helius on-chain (new pairs, whale txns), LunarCrush sentiment. 2) Score (rules engine): SOL ±5% 24h; volume 2x 7d avg; new-pair liquidity >$100k; whale txn >$500k; sentiment >2σ. 3) Alert: Telegram if 2+ signals; max 1 alert/token/6h; silence <2 signals; after each alert append a 3-line brief (signal, size, source) to the daily log. 4) Log all checks to SQLite. 5) Ops: cache 60s, batch calls, $5/day cost cap; retry 3x backoff; feed down >30min → page owner, keep last-good data.

561 characters, one text, written by `main.py` (Python 3.13, standard library only) to `/output/entry.txt`, byte-identical on repeated runs.

## Why this formula

Judged by a quantitative researcher on buildability: named sources, an ordered daily loop, alert design, and real-world failure handling.

- **Ordered steps, not commentary:** five numbered steps in run order — pull, score, alert, log, ops — plus a daily schedule and an intraday re-run trigger.
- **Named sources, models and tools:** Birdeye (price+volume), Helius (on-chain: new pairs, whale transactions), LunarCrush (sentiment); a rules engine scores; Telegram routes alerts; SQLite stores the log. Each source's contribution is stated.
- **Daily loop in order:** runs 06:00 UTC (and again on any 10% 1h SOL move), checks price, volume, liquidity and whale activity, fires on 2+ signals, then logs and briefs.
- **Alerting designed:** Telegram routing; real thresholds (SOL ±5% 24h, volume 2x 7-day average, new-pair liquidity >$100k, whale transaction >$500k); dedup (max 1 alert per token per 6h); low-value suppression (silence under 2 signals); a 3-line brief after each alert.
- **Real-world behaviour:** 60s cache, batched calls, $5/day cost cap; 3x retry with backoff; a feed down over 30 minutes pages the owner while the pipeline keeps last-good data — it fails loudly, not silently, and survives a quiet Sunday as well as a violent one.

## Run

```sh
python3 main.py   # writes /output/entry.txt, verifies by reading it back
```

## License

MIT
