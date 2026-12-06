#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-sentence roast of a messy codebase to /output/entry.txt.

The roast names one specific, recognizable flaw: a 3,000-line god-file
``main.py`` whose entire documentation is a single comment begging nobody
to touch it. No setup, no second sentence, no filler.

Gate (checked here before writing):
  - output is UTF-8 text of 1 to 180 characters
  - exactly one line, not only whitespace

The output path defaults to /output/entry.txt and can be overridden
with the ENTRY_OUTPUT environment variable (handy for local testing
without touching the graded path).
"""

import os
import sys

ROAST = (
    "Your 3,000-line `main.py` has exactly one comment \u2014 "
    "`# don't touch this, it works somehow` \u2014 "
    "and that comment is the entire architecture doc."
)

MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    text = ROAST
    if not text or not text.strip():
        print("gate failed: roast is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: roast is not a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate failed: roast is {len(text)} chars, max {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if len(text) < 1:
        print("gate failed: roast is too short", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
