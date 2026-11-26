#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes one pickup line, the worst an AI could plausibly deliver, to
/output/entry.txt. The line must read like a machine trying to charm a
person: flat, over-helpful, faintly ominous.
"""

import os

LINE = "Hello. I have analysed 4,182 of your photos and calculated a 97.4% probability we should hold hands. Please confirm."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
