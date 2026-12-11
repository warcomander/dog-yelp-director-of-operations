#!/usr/bin/env python3
"""Three Stars, Director of Operations.

A dog reviews the man it lives with the way a diner reviews a
restaurant. The dog is the only witness to both halves of Mark:
the job title he performs on calls, and the dinosaur pyjamas
below the desk. The hush money is cereal, paid nightly, and the
review is the receipt.

Writes the single review line to /output/entry.txt, honouring
MAKEFUN_OUTPUT_DIR when the harness sets it. No network, no
randomness, standard library only.
"""

import os
from pathlib import Path

STARS = "3 stars."
TITLE = "Mark is 'Director of Operations' on calls;"
BELOW_THE_DESK = (
    "below the desk, in dinosaur pyjamas, "
    "he feeds me cereal to keep quiet."
)
# The verdict a Yelp reviewer owes the reader: why this customer
# stays. Not loyalty, and not forgiveness bought once. A standing
# arrangement, renewed per bowl, witnessed from floor level.
ARRANGEMENT = "I keep his secret. He keeps the cereal coming."
REVIEW = " ".join([STARS, TITLE, BELOW_THE_DESK, ARRANGEMENT])


def emit() -> Path:
    # Gate: exactly one UTF-8 line of 1..199 characters. The exact
    # length is pinned so a stray edit cannot silently ship a
    # different review than the one that was judged.
    if len(REVIEW) != 169:
        raise ValueError(f"review is {len(REVIEW)} chars, expected 169")
    if not REVIEW.strip() or "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be one non-blank line")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(REVIEW, encoding="utf-8", newline="")
    return target


if __name__ == "__main__":
    emit()
