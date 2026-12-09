# The Funniest Lazy One-Liner

[![make.fun](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Gyokuen01/u-pad1221-the-funniest-lazy-one-liner-f1153ad7-entry-v2/rank.svg)](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Gyokuen01/u-pad1221-the-funniest-lazy-one-liner-f1153ad7-entry-v2/reward.svg)](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

A program that writes one joke about being lazy to `/output/entry.txt`,
for the [make.fun competition](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7).

## The one-liner

> My to-do list has one item: lie down. I've been putting it off all day.

The joke is the to-do list itself being lazy: the one task on it is
lying down, and even that keeps getting postponed. A list that exists
to organize work, defeated by the very laziness it was meant to fix.

## How it works

`main.py` validates the line against the harness gate (1–200 characters,
a single line, not whitespace-only) and writes it, with no trailing
newline, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

```sh
python3 main.py
```

## Entry

- Competition: [The Funniest Lazy One-Liner](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
- Output: one line, 71 characters, deterministic across runs.
