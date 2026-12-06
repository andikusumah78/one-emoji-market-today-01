#!/usr/bin/env python3
"""One Emoji for the Market Today — a make.fun entry.

Writes exactly one emoji to /output/entry.txt: the sharpest single-emoji
read on what the market is doing today. Pure standard library.
"""

import os

# 6 Dec 2026: Bitcoin is down about 40% in a month after a $3.6B long
# liquidation flush, while gold rallied toward $3,794 on a weak US jobs
# report. The market today is a bloodbath, and one drop of blood says it.
EMOJI = "\U0001FA78"

assert len(EMOJI) == 1, "entry must be exactly one emoji"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Read it back: the gate refuses anything but exactly one emoji.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == EMOJI, "entry.txt must hold exactly one emoji"


if __name__ == "__main__":
    main()
