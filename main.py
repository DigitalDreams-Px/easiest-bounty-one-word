#!/usr/bin/env python3
"""The Easiest Bounty in the World — one-word entry.

Writes exactly one word to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set).

The word: apricity — the warmth of the sun on a cold winter's day.
It is a real word, beautiful and strange at once: a small, specific
kind of warmth you only notice when the air around it is cold.
It lands in one breath, needs no explanation, and is not the
obvious word anyone reaches for first.
"""

import os

WORD = "apricity"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one word, no trailing newline, nothing else.
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    # Self-check against the bounty gate: UTF-8 text, 1 to 280
    # characters, not only white space, and exactly one word.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 280, "entry outside the 1-280 char gate"
    assert text.strip(), "entry is only white space"
    assert len(text.split()) == 1, "entry is not exactly one word"
    assert text.split()[0] == WORD, "entry word mismatch"
    print(WORD)


if __name__ == "__main__":
    main()
