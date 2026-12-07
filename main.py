"""Christmas Day Bitcoin Call entry.

Writes a short, reasoned BTC outlook ending in one Christmas Day 2026
price call to $MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "Bitcoin trades $47,100 on 7 Dec after a violent round trip, falling to "
    "$40,953 over the weekend, its lowest since January 2024, on fears AI "
    "could break encryption, then rebounding 7-8% in a day (range "
    "$43,400-$47,500). The bounce is real; the damage is not: BTC is down "
    "20% in 7 days, 37% in 30 days and 47% year-to-date, after closes of "
    "$45,500, $43,079, $47,201 on 4-6 Dec. Supply is tight, 20.12m of 21m "
    "coins mined, but scarcity does not set an 18-day price; fear and "
    "positioning do. Expect year-end sellers to use this strength to exit, "
    "fading the bounce. Christmas Day call: $44,000 (range $40,000-$48,000), "
    "confidence 55%. Wrong if: BTC holds above $48,000 into 15 Dec, or ETF "
    "inflows or an AI-encryption reassurance drives a close above $50,000."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
