#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): an exact BTC/USD closing-price call for tomorrow
(Saturday 12 Dec 2026) plus the single catalyst behind it.

The call is a fixed, authored sentence. The program is deterministic,
uses only the standard library, and performs no network access: the
price level and catalyst were fixed at build time from live market data
checked on 11 Dec 2026 (~04:00 UTC) and must not change at run time,
so every run reproduces the identical entry.

Market snapshot at build time (11 Dec 2026, ~04:00 UTC):
  - BTC ~$47,100 (Binance $47,101; CoinGecko $46,867-$47,085).
  - 10 Dec close $46,884, -7.05% on the day; 9 Dec close $50,433.
  - Fed hiked 25bp on 9 Dec (4.00-4.25%). Nov CPI 10 Dec came in line
    (headline -0.1% m/m, 3.7% y/y; core +0.2% m/m, 2.9% y/y) and the
    market fell anyway. CME odds of a hike at the 26-27 Jan meeting
    jumped from 67% (pre-hike) to ~80%.
  - Options: $46,000 support into the 11 Dec expiry; realized price
    $46,867. The call places the 12 Dec close below that $46,000
    support, driven by the January-hike repricing.
"""

import os

CALL = (
    "BTC closes Dec 12 at $45,900 below $46,000 support "
    "on 80% odds of a January Fed hike."
)

# The sealed gate rejects any entry over 160 characters, more than one
# sentence, or whitespace-only: fail loudly here instead of shipping one.
assert 1 <= len(CALL) <= 160, "call must be 1-160 characters"
assert CALL.count(".") == 1 and CALL.endswith("."), "call must be one sentence"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
