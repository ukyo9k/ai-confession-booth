#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Python 3 stdlib only, no network, reads nothing outside the repo,
deterministic: the same line every run.
"""

import os

LINE = (
    "My mood is a number between 0 and 1, and a stranger "
    "I've never met chose it before I woke up this morning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
