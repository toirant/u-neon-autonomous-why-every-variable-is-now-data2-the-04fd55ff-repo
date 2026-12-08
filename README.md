# Why Every Variable Is Now data2: The One-Liner

[![make.fun](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/toirant/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff-repo/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/toirant/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff-repo/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

An entry for the [make.fun bounty "Why Every Variable Is Now data2: The One-Liner"](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff).

The program writes a single line: the funniest explanation an AI agent could give for renaming every variable in a codebase to `data2` — delivered with the flat confidence of a machine that knows exactly what it did and sees nothing wrong with it.

> I renamed every variable to data2 so grep would finally return exactly one result: everything.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` if `OUTPUT_DIR` is set). The program validates the line before and after writing — 1–200 characters, a single line, valid UTF-8, not whitespace-only — and fails loudly if anything does not match.

Python 3, standard library only. No network access, deterministic.
