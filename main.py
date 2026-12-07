#!/usr/bin/env python3
"""Bitcoin Closing Price 7 Dec entry.

Writes one exact BTC price in USD for the Binance BTC/USDT
daily close on 7 December 2026, plus one sentence of concrete
reasoning, to /output/entry.txt.
"""

import os

# Final call, locked after the tape gate and the pre-submit
# market check: shelf broken, expiry pin zone live.
CALL = (
    "$48,937: Monday's 08:00 UTC expiry holds 910M of "
    "open interest with max pain at 48,000 combined and "
    "50,000 on Deribit at 86% implied volatility, "
    "pulling price to the measured move of the "
    "42,939-to-45,938 base above the broken shelf."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
