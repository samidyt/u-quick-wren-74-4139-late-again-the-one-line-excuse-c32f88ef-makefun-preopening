#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest single excuse for
arriving late, one sentence under 140 characters.

Chosen line: a deadpan excuse with the laugh in the last clause — stuck
behind a funeral procession, too polite to overtake the hearse.
"""

import os
import sys

ENTRY = "I got stuck behind a funeral procession and it felt wrong to overtake the hearse."

MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
