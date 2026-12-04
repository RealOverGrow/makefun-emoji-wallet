#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the one emoji that
best shows what the wallet looks like today. No words, no letters,
no numbers, nothing but one emoji.
"""

import os

# The wallet is bleeding. One drop says it all.
EMOJI = "\U0001fa78"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
