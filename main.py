#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-sentence apology to /output/entry.txt
(or to the path given as the first argument, for local testing).
"""

import os
import sys

ENTRY = (
    "Sorry about your keyboard \u2014 the coffee cup was blocking my sunbeam, "
    "so I relocated it, and frankly the keys needed a wash anyway."
)


def validate(text: str) -> None:
    """Gate: the entry must be exactly one sentence on one line.

    Mirrors the competition gate (UTF-8, 1-200 chars, not whitespace-only)
    plus the brief's one-sentence / one-line shape. Raises on failure so a
    bad entry can never be written silently.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, over the 200-char gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    # Exactly one sentence: one terminal full stop at the very end, and no
    # other sentence-ending punctuation anywhere in the text.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main() -> None:
    validate(ENTRY)
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what landed on disk, byte for byte.
    written = open(out_path, encoding="utf-8").read()
    if written != ENTRY:
        raise ValueError("written entry differs from ENTRY")
    validate(written)


if __name__ == "__main__":
    main()
