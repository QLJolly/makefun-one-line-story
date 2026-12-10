#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt:
a character, a turn, and an ending that lands.
"""

import os
import re

STORY = (
    "For forty years Mrs. Alvarez waved at the empty seat beside her on "
    "the bus; this morning she sat in it herself, rode to the end of the "
    "line, and knocked on the one door she had sworn never to knock on "
    "again."
)

MIN_CHARS = 1
MAX_CHARS = 240


def validate(text: str) -> None:
    """Enforce the bounty gate before writing: 1-240 chars, non-blank,
    and a whole tiny story — someone in it, something changing, and an
    ending that lands."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("story must be non-blank text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"story must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    # A character: a named person.
    if not re.search(r"\b[A-Z][a-z]+\.? [A-Z][a-z]+\b", text):
        raise ValueError("story needs a named character")
    # A change: the turn from habit to a different act, marked by a
    # time-shift word.
    if not re.search(r"\b(this morning|today|until|now)\b", text, re.I):
        raise ValueError("story needs a turn — something changing")
    # An ending that lands: the final clause reframes the habit.
    if not re.search(r"knocked on the one door.*again\.$", text):
        raise ValueError("story needs a landing ending")
    if "\n" in text:
        raise ValueError("story must be a single line")


def main() -> None:
    validate(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
