"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes a single static ETH call for the next trading day to
/output/entry.txt. The call is embedded in this file on purpose: the
grading sandbox has no network and must be deterministic, so the price
levels and the catalyst were grounded in live market data at build
time (9 Dec 2026, ~07:10 WIB) instead of being fetched at run time.

Build-time grounding
--------------------
- ETH ~$1,433 (Binance/CoinGlass ~$1,430-1,434; 24h range $1,406-1,467).
- Down ~14% over the last 7 days: the call is a bounce, not a chase.
- Catalyst: the US November CPI print, Thursday 10 Dec 2026, 8:30am ET.
  Consensus is -0.1% month on month (FactSet/Bloomberg median; core
  +0.2%), driven by falling gasoline prices. A cool print is the
  single checkable event that lifts risk assets tomorrow.
- Target $1,500 sits above the 8 Dec high ($1,467) and below the
  7 Dec high ($1,518): a real next-day move, not a fantasy.
- Invalidation $1,400 sits just under the 24h low (~$1,406): trading
  below it kills the bounce thesis outright.

The output is one sentence, 118 characters, one direction, one
catalyst, one exact invalidation price. No hedging, no range.
"""

import os
import sys

ENTRY_TEXT = (
    "ETH climbs to $1,500 tomorrow as Thursday's November CPI prints "
    "a cool -0.1% month on month; invalidated below $1,400."
)


def output_path() -> str:
    """Where the entry goes: $OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main() -> int:
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 240) or not text.strip():
        print(f"entry is {len(text)} chars, outside the 1-240 gate", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
