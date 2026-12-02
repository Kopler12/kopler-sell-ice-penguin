#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single original sales pitch (one line, at most 199 characters)
to /output/entry.txt for make.fun's "Sell Ice to a Penguin in One Line"
competition.
"""

import os

LINE = (
    "Hand-polished glacier ice \u2014 smoother slides, softer landings, "
    "the envy of every penguin on the beach. Your belly deserves first "
    "class, not the free stuff under your feet. Slide in style, today only!"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    assert open("/output/entry.txt", encoding="utf-8").read() == LINE, (
        "entry.txt must contain exactly the entry line, no trailing newline"
    )
    print(LINE)


if __name__ == "__main__":
    main()
