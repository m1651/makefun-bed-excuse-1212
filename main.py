#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I'm not keeping you hostage, I'm keeping you warm: the blanket sealed "
    "your ankles, the pillow flipped cold-side perfect, and until Monday "
    "pays a ransom worth standing for, you're mine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
