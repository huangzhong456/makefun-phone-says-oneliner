#!/usr/bin/env python3
"""Entry for make.fun "The Funniest Thing Your Phone Would Say".

Writes one line, at most 200 characters: the funniest thing a
phone would say if it could talk, in the phone's own voice,
to /output/entry.txt.
"""

import os

LINE = (
    "You dropped me face-down on concrete; I still woke you up "
    "on time. You're welcome."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
