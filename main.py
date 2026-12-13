"""Bitcoin Next Friday: one exact number, one concrete reason.

Basis, checked 13 Dec 2026: BTC traded near $47,650 after a roughly
10% weekly bounce, but US spot ETF flows turned negative again on
Thu-Fri ($238M out) following the Federal Reserve's 9 Dec rate hike.
That reversal, right after the first weekly ETF inflow in seven
weeks, is the single reason behind a slightly lower Friday print.
"""

import os

LINE = (
    "Bitcoin closes Friday Dec 18 at $46,780: ETF flows reversed, "
    "$238M out Thu-Fri after the Dec 9 hike, so the first inflow "
    "week in seven is leaking."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
