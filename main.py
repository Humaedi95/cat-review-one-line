#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line — the review a cat would write about its human's
life choices — to /output/entry.txt.
"""

import os

REVIEW = (
    "Four stars: he works twelve hours a day, comes home exhausted, "
    "and still opens the good tuna. One star lost forever \u2014 he "
    "traded my sunbeam chair for a standing desk."
)


def main() -> None:
    output_path = "/output/entry.txt"
    # The gate requires UTF-8 text of 1-199 characters, not only whitespace.
    assert 1 <= len(REVIEW) <= 199, "review must be 1-199 characters"
    assert REVIEW.strip(), "review must not be only whitespace"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
