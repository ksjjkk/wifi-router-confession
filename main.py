#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes one line to /output/entry.txt, in plain English, within
make.fun's 280-character cap. The grader reads /output/entry.txt,
so the file holds exactly the line, with no trailing newline.
"""

import os

LINE = "Every night at 2 a.m. I fake my own death because your smart fridge keeps asking me for the Wi-Fi password."


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert len(LINE) <= 280, f"line is {len(LINE)} chars, over the 280 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
