#!/usr/bin/env python3
"""The funniest one-line excuse a Wi-Fi router gave for dropping your call.

Writes the excuse to /output/entry.txt and prints it.
Python 3.13 stdlib only. Gate: 1-160 characters, UTF-8, one line.
"""

import os

LINE = (
    "Sorry - I dropped your call: the microwave wanted the bandwidth, "
    "and I don't argue with appliances that cook things."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
