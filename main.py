#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure stdlib. The text is at most 600 characters, as the gate requires.
"""

import os
import sys

FORMULA = (
    "07:00 UTC daily: 1) Helius webhooks stream new mints + labeled wallets; "
    "Birdeye pulls 24h price/volume/liquidity for top 200; "
    "Dexscreener flags pairs <$50k liquidity or honeypot. "
    "2) Jupiter quotes exit prices; z-score model ranks movers vs 30d baseline. "
    "3) Alert only on volume +300% vs 7d median, liquidity -40%, or mint from "
    "labeled dev wallet. Route: Telegram bot, instant alerts + 07:30 digest. "
    "Dedup: same token+signal 1x per 6h, 30-min cooldown. "
    "4) Helius 10 req/s, Birdeye 100/min; cache 5 min, retry 3x with backoff, "
    "skip missing fields, log gaps; on outage page loudly, never trade blind."
)


def main() -> int:
    text = FORMULA.strip()
    if not text:
        print("error: formula text is empty", file=sys.stderr)
        return 1
    # Gate text is single-line prose: reject control characters (except tab,
    # which str methods would otherwise let through into the output file).
    if any(ord(ch) < 32 and ch != "\t" for ch in text):
        print("error: formula contains control characters", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: formula is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if len(text) > 600:
        print(f"error: formula is {len(text)} chars, over the 600 cap",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
