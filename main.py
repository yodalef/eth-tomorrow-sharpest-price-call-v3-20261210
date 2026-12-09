"""ETH Tomorrow: Sharpest Price Call Wins.

A tiny program that writes a single sharp ETH/USD call for the next
trading day to /output/entry.txt.
"""

import os
import sys


def build_call() -> str:
    """Compose the call: direction, catalyst, target and invalidation."""
    # ETH is near $1,510 after bouncing off the $1,402 low; tomorrow brings
    # the November CPI print, the one scheduled event that can move it.
    direction = "ETH hits $1,560 tomorrow"
    driver = "a cooler CPI print forces shorts to cover"
    follow_through = "squeezing the market higher after the $1,400 low held"
    invalidation = "The call is dead if ETH closes below $1,450."
    # The invalidation sits below today's level but above the recent low,
    # so a close under it would mean the bounce itself has failed.
    return f"{direction} as {driver}, {follow_through}. {invalidation}"


def main() -> int:
    entry = build_call()
    limit = 240
    if not (1 <= len(entry) <= limit):
        print(f"entry is {len(entry)} chars, outside the 1-{limit} gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"wrote {len(entry)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
