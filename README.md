# Late Again: The One-Line Excuse-Off

[![Late Again: The One-Line Excuse-Off](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/samidyt/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef-makefun/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/samidyt/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef-makefun/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

Entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef):
a program that writes the funniest single excuse for arriving late, one
sentence under 140 characters.

## The line

> I got stuck behind a funeral procession and it felt wrong to overtake the hearse.

81 characters, one sentence. The laugh lands in the last clause — a small,
deadpan politeness applied to a hearse — and it reads like something a real
person would actually say to a boss: nobody overtakes a funeral procession,
so the delay explains itself. Fresh premise, no alarm, no traffic, no dog.

## How it works

`main.py` writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints it to stdout. It self-checks
the gate before writing: the entry must be 1–140 characters, a single line,
and not only whitespace — otherwise it exits non-zero and writes nothing.

## Run

```sh
python3 main.py
```
