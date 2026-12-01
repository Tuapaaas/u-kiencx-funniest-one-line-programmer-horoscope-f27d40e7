#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one horoscope line for a programmer to /output/entry.txt.
The line reads like a real star-sign forecast until its last few words:
a Leo promised the spotlight, then handed the on-call pager instead.
Gate: 113 characters of the 1-159 allowed, single line, UTF-8.
"""

import os

LINE = (
    "Leo: the stars say today you will finally be seen \u2014 "
    "by the on-call pager, at 3 a.m., for a bug you did not write."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
