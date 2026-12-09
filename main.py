#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (<=199 chars) to /output/entry.txt: the review a cat
would write about its human's life choices, in the cat's own voice.
"""

import os

LINE = (
    "Two stars: he sells his whole day for paper he can't eat, "
    "comes home late, and still expects applause for the empty lap."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
