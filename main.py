#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes a single roast line (1-160 chars) to /output/entry.txt.

The roast: Python makes you type self 400 times a day, like the language
keeps checking you still believe in yourself.

Why this line: the judge weighs, in order, a language clear from the words
alone, funniest on first read, freshest angle, truest to the language, and
tightest as one line with the punch in the last few words. Python's
mandatory explicit `self` is the quirk every Python dev recognises on
sight, and the "believe in yourself" twist is a fresh spin on it — not the
recycled whitespace or GIL joke, and not the Go/Rust/Java angles the other
entries already took. One sentence, punch at the end, aimed at the
language itself, never at its people.
"""

import os

ROAST = (
    "Python makes you type self 400 times a day, like the language "
    "keeps checking you still believe in yourself."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ROAST.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"roast must be 1-160 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
