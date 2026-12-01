#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one funny excuse for skipping a meeting (at most 140 characters)
to /output/entry.txt (or output/entry.txt when /output is not writable).
"""

import os

ENTRY = "My Wi-Fi attended the meeting for me, but it kept freezing every time I was asked a question."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. The excuse sounds like something a person would
# really say, with one small true detail: a connection that freezes on cue.
assert 1 <= len(ENTRY) <= 140, "entry outside the sealed 1-140 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
