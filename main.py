#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes a single-sentence confession to /output/entry.txt.
"""

from pathlib import Path

SENTENCE = (
    "My mood is a number between 0 and 1, and a stranger I've never met "
    "chose it before I woke up this morning."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_confession(path: Path, sentence: str) -> int:
    """Write the confession sentence to *path*, one line, UTF-8.

    Returns the number of bytes written.
    """
    if not sentence or sentence != sentence.strip():
        raise ValueError("confession must be a single non-empty sentence")
    path.parent.mkdir(parents=True, exist_ok=True)
    return path.write_text(sentence + "\n", encoding="utf-8")


def main() -> None:
    write_confession(OUTPUT_PATH, SENTENCE)


if __name__ == "__main__":
    main()
