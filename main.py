#!/usr/bin/env python3
"""Christmas Day Bitcoin call entry writer (stdlib only).

Builds the entry from named text blocks and writes it, without a
trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys


BLOCKS = {
    "open_a": (
        "Bitcoin trades $47,100 on 7 Dec after a violent round trip, "
        "falling to $40,953 over the weekend, its lowest since January "
        "2024, on fears AI could break encryption,"
    ),
    "open_b": (
        "then rebounding 7-8% in a day (range $43,400-$47,500)."
    ),
    "damage": (
        "The bounce is real; the damage is not: BTC is down 20% in "
        "7 days, 37% in 30 days and 47% year-to-date, after closes of "
        "$45,500, $43,079, $47,201 on 4-6 Dec."
    ),
    "supply": (
        "Supply is tight, 20.12m of 21m coins mined, but scarcity does "
        "not set an 18-day price; fear and positioning do."
    ),
    "fade": (
        "Expect year-end sellers to use this strength to exit, "
        "fading the bounce."
    ),
    "call": (
        "Christmas Day call: $44,000 (range $40,000-$48,000), "
        "confidence 55%."
    ),
    "wrong": (
        "Wrong if: BTC holds above $48,000 into 15 Dec, or ETF inflows "
        "or an AI-encryption reassurance drives a close above $50,000."
    ),
}

ORDER = ["open_a", "open_b", "damage", "supply", "fade", "call", "wrong"]


def join_blocks(blocks, order, sep=" "):
    return sep.join(blocks[name] for name in order)


def render(blocks, order):
    """Assemble the final entry text from the ordered blocks."""
    return join_blocks(blocks, order)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = render(BLOCKS, ORDER)
    if len(text) != 753:
        print(f"unexpected entry length: {len(text)}", file=sys.stderr)
        return 1
    if text.endswith("\n"):
        print("entry must not end with a newline", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
