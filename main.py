#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to entry.txt:
a character (a father), a turn (a sacrifice repaid), and an ending
that lands (the piano comes home). Chosen by pairwise judging over
twelve candidate lines: this one wins on wholeness (a full arc in
one sentence), on the turn (sold piano returns at graduation), and
on the ending (the last words reframe the sale as a loan repaid
in music), in a specific first-person voice with no wasted word.

The line is a constant, so every run produces byte-identical output.
Standard library only; no network, no input files.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output/entry.txt.
The file holds the line with no trailing newline.
"""

import os
import sys

STORY = (
    "I sold my piano to pay for my daughter's medical school, "
    "and at her graduation she played the one song I taught her "
    "\u2014 on the piano she bought back."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
