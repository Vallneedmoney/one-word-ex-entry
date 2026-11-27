#!/usr/bin/env python3
"""One Word From Your Ex — writes exactly one word to /output/entry.txt.

The word is "Practice": the word an ex would use to describe you. You were
never the real thing, just the rehearsal before it.
"""

import os

WORD = "Practice"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    # Self-check against the gate: UTF-8 text of 1 to 24 characters, exactly
    # one word, not only white space. Fail loudly rather than ship a bad file.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if not 1 <= len(written) <= 24 or len(written.split()) != 1:
        raise ValueError("entry.txt failed the gate: %r" % written)


if __name__ == "__main__":
    main()
