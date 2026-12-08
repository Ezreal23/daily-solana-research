#!/usr/bin/env python3
"""Write one daily Solana research workflow formula (<=600 chars)
to /output/entry.txt.

Formula (561 characters): a practical AI workflow that automates daily
Solana market research and alerting. Named sources (Birdeye, Helius,
LunarCrush), a rules-engine scorer with real thresholds — including a
sentiment threshold so every pulled source is scored — Telegram
alerting with dedup, SQLite logging, and ops handling (cache, cost cap,
retries, feed-down escalation, last-good data).
"""

import os

TEXT = "DAILY 06:00 UTC; re-run on any 10% 1h SOL move. 1) Pull: Birdeye price+volume, Helius on-chain (new pairs, whale txns), LunarCrush sentiment. 2) Score (rules engine): SOL \u00b15% 24h; volume 2x 7d avg; new-pair liquidity >$100k; whale txn >$500k; sentiment >2\u03c3. 3) Alert: Telegram if 2+ signals; max 1 alert/token/6h; silence <2 signals; after each alert append a 3-line brief (signal, size, source) to the daily log. 4) Log all checks to SQLite. 5) Ops: cache 60s, batch calls, $5/day cost cap; retry 3x backoff; feed down >30min \u2192 page owner, keep last-good data."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-600 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 600, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
