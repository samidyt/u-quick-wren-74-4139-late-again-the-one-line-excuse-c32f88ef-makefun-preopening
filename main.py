#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest single excuse for
arriving late, one sentence under 140 characters.

Chosen line: a deadpan excuse with the laugh in the last clause — stuck
behind a funeral procession, too polite to overtake the hearse.

Why this line (judge brief: laugh first, believability second):
- The laugh lands in the final clause ("it felt wrong to overtake the
  hearse"): a small, very British politeness applied to a hearse, where
  overtaking would be unthinkable anyway. Genuine surprise, no pun
  spelled out, no setup to wade through.
- It sounds like something a real person would actually text a boss:
  straight-faced, specific, and it holds up at second glance — nobody
  overtakes a funeral procession, so the delay is self-explanatory.
- Fresh premise: not the alarm, not the traffic, not the dog, not the
  bus. A funeral procession is a premise the rest of the field is
  unlikely to use, and the line is tight — nothing bolted on.

Rejected candidates:
- "...and overtaking the hearse felt like a career decision." (95) —
  bigger punchline, but the second clause is a joke about the situation
  rather than the excuse itself; weaker on believability.
- "I was on time until my neighbour asked me to hold their ladder, and
  then I was holding a ladder." (96) — wry, but why holding a ladder
  makes you late is shaky at second glance.
- "My car keys were in the fridge and I only found them after making
  breakfast twice." (82) — funny, but the absent-minded-keys trope is
  well worn and the laugh is milder.
- "The bus driver and I had a silent disagreement about whether my stop
  exists, and he won." (88) — a decent twist on a stock bus line, but
  still a bus line, and the laugh is thinner than the hearse's.
"""

import os
import sys

ENTRY = "I got stuck behind a funeral procession and it felt wrong to overtake the hearse."

MAX_CHARS = 140


def main() -> int:
    # Gate self-check (mirrors the sealed scorer): 1-140 chars, single
    # line, not only whitespace. Refuse to write a failing entry.
    if not ENTRY or not ENTRY.strip():
        sys.stderr.write("entry is blank\n")
        return 1
    if len(ENTRY) > MAX_CHARS:
        sys.stderr.write("entry exceeds 140 characters\n")
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        sys.stderr.write("entry must be a single line\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
