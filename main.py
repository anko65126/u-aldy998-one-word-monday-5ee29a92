#!/usr/bin/env python3
"""Write one word for Monday.

The program holds a single fixed word, checks it against the
published 1-16 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

Monday arrives every week without asking, like a newsletter nobody
remembers signing up for. The only honest reply fits in one word.
"""

import os

# One word for Monday: the reply to a week that subscribed itself.
MONDAY_WORD = "Unsubscribe"

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 16


def main() -> None:
    size = len(MONDAY_WORD)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-16")
    # 11 characters: one word, no punctuation, nothing left to trim.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MONDAY_WORD)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != MONDAY_WORD:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
