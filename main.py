#!/usr/bin/env python3
"""One Star, Five Stars for the Food entry.

Writes one sentence to /output/entry.txt: an alien tourist's one-star
review of planet Earth that still slips in a real compliment about
the food. The gate requires UTF-8 text of 1 to 200 characters, a single
sentence, not only white space. Turn: the complaint (queues, glowing
rectangles, exhaust) collapses into praise — the noodles alone justify
the interstellar parking fine.
"""

import os

REVIEW = (
    "One star: the locals queue for hours to stare at glowing rectangles, "
    "the air tastes of exhaust, but the noodles \u2014 the noodles alone "
    "justify the interstellar parking fine."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(REVIEW) <= 200:
        raise ValueError(f"review is {len(REVIEW)} chars, must be 1-200")
    if REVIEW != REVIEW.strip() or "\n" in REVIEW:
        raise ValueError("review must be a single line with no surrounding whitespace")
    if REVIEW.count(".") != 1:
        raise ValueError("review must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
