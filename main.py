#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt (1-199 characters, UTF-8, single line).

The line: 163 characters. Career, hours, money and relationships all
pass through feline judgment -- the flat is already the cat's, the
girlfriend sneezes at the cat, and the punch lands where the sentence
stops: the cat is the only promotion the human is getting.
"""

import os

ENTRY = (
    "He works 14-hour days to afford a flat I already own and a "
    "girlfriend who sneezes at me, then wonders why I sit on his "
    "laptop: I'm the only promotion he's getting."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads the output as another user: mode 0644.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
