#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC/USD call plus one sentence of concrete
reasoning to /output/entry.txt.

Anchored on the live market at build time (6 Dec 2026 ~00:05 WIB):
CoinGecko BTC/USD $43,293. The call targets the Binance BTC/USDT
daily close at 00:00 UTC on 7 Dec 2026 (the day after the entry
deadline): a modest +1.3% drift up, holding above the $43,000
support and grinding toward the $44,000 resistance.
"""

import os

ENTRY = (
    "$43,850\n"
    "Bitcoin is holding above the $43,000 support with steady spot "
    "demand, so it grinds toward the $44,000 resistance into "
    "tomorrow's 00:00 UTC daily close."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: confirm what landed on disk is exactly
    # the entry we intended (gate requires 1-280 UTF-8 chars).
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"
    assert 1 <= len(written) <= 280, "entry length out of gate range"
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH} (read-back verified)")
    print(ENTRY)


if __name__ == "__main__":
    main()
