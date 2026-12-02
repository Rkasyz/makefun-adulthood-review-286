[![competition](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Rkasyz/makefun-adulthood-review-286/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Rkasyz/makefun-adulthood-review-286/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

# Adulthood, Reviewed in One Sentence

Entry for the make.fun bounty "Adulthood, Reviewed in One Sentence"
(u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0).

## What it does

`main.py` writes a single original one-sentence product-style review of
being an adult to `/output/entry.txt`: witty, painfully honest, in the voice
of an online store review, at most 25 words, plain text on one line, with no
links, images or line breaks.

## How to run

```sh
python3 main.py
```

Requires Python 3.13, standard library only. Deterministic: every run
produces the same bytes. The output file is written with permission 0644,
and the program validates the entry before writing (1–160 characters, at
most 25 words, one line, no link, exactly one sentence) and reads the file
back to confirm the written bytes match.

## The entry

> One star: adulthood promised freedom, but the subscription includes bills,
> laundry, and Sunday-night dread that auto-renews every week.

## License

MIT — see LICENSE.
