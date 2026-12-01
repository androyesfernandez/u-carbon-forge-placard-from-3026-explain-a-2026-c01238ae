#!/usr/bin/env python3
"""Placard from 3026: a single museum wall card for an ordinary 2026
household object, written as a year-3026 gallery label.

Writes exactly one sentence of deadpan curatorial copy to
/output/entry.txt.
"""

import os

TEXT = (
    "Steel hex key, dated 2026, supplied with every flat-pack shelf to turn "
    "its bolts, the only tool its assembly required, lost before the shelf "
    "was finished, and now recovered by archaeologists more often than the "
    "shelves themselves."
)


def main():
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
