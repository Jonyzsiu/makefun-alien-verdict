#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict -- make.fun bounty entry.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``
(default ``/output``).

The text is a fixed constant: no randomness, no clock, no network, no
input files, so every run produces byte-identical output.
"""

import os

REVIEW = (
    "One star. The complimentary water costs extra, the locals queue "
    "for hours to photograph a rock, and checkout is a traffic jam "
    "they invented themselves."
)

MAX_CHARS = 250
MAX_SENTENCES = 2
MAX_WORDS = 35


def validate_review(text: str) -> None:
    """Check the review against every hard constraint of the bounty.

    Raises ValueError naming the first broken rule, so a bad review
    fails loudly instead of being submitted.
    """
    if not text or text.strip() != text or not text.strip():
        raise ValueError("review must be non-empty text with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, over the {MAX_CHARS} limit")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"review is {len(text.split())} words, over the {MAX_WORDS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single block of text")
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) > MAX_SENTENCES or not text.endswith("."):
        raise ValueError("review must be at most two sentences ending in a period")
    if "http" in text or "www." in text:
        raise ValueError("review must contain no links")
    lowered = text.lower()
    if "one star" not in lowered:
        raise ValueError("review must keep the one-star verdict voice")
    if not any(word in lowered for word in ("water", "queue", "traffic", "rock")):
        raise ValueError("review must land one specific traveller grievance")


def main() -> int:
    validate_review(REVIEW)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)
    print(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
