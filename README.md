# One Line Only: The Late-for-Work Excuse Contest

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/aurorabelle788/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40-v1/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/aurorabelle788/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40-v1/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40): the single funniest one-line excuse for being late to work.

## The line (91 characters, one line)

> Sorry I'm late, the elevator held a meeting about my performance and wouldn't let me leave.

Why this one: it names the lateness and the workplace up front, then twists an everyday office object into an absurd escalation — the elevator holding a performance meeting — with a deadpan close. No traffic, alarm clock, or flat tyre; one concrete detail, said straight-faced at the office door.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` outside the grader's container), with a gate self-check (1–120 characters, non-whitespace, single line) and a round-trip read-back check.

## License

MIT — see [LICENSE](LICENSE).
