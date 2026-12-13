"""Bitcoin Next Friday: one number, one reason.

Spot check at build time (13 Dec 2026, CoinGecko): BTC $47,938,
+1.1% in 24h, +10.2% in 7 days, -19.0% in 14 days, -32.4% in 30 days.
That is a relief bounce inside a steep monthly downtrend, with the
round-number level overhead where trapped longs from the breakdown
can exit near breakeven. Short-covering can lift price toward that
supply, but fresh spot demand has not yet proven it can absorb it,
so the call pins just below round-number resistance next Friday.
"""

import os

LINE = (
    "BTC $49,380 next Friday: the +10% bounce after a -32% month is "
    "short-covering into trapped-long supply, capping it just under "
    "round-number resistance."
)


def main() -> None:
    # Gate: one line, 1-160 characters, exactly one dollar figure.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.count("$") == 1 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
