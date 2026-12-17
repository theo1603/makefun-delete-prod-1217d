#!/usr/bin/env python3
"""Leave one short, polite note after a catastrophic mistake."""

import os

LINE = (
    "I do hope this note finds you well: I've accidentally deleted "
    "production, I'm ever so sorry, thank you for your understanding, "
    "and please don't rush to reply — do take care."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
