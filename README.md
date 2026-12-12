# Noodle Yelp: Third Packet

[![make.fun bounty](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/febry10/noodle-yelp-third-packet/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/febry10/noodle-yelp-third-packet/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A one-line Yelp-style review spoken first-person by a single packet of
instant noodles, rating the person who boils it at 2 a.m. Built for
make.fun's "Your Instant Noodles' One-Line Yelp Review of Your Life
Choices" bounty.

## What it does

`main.py` writes the review line (127 characters, within the 199-character
limit) to `$OUTPUT_PATH`, or to `/output/entry.txt` when `OUTPUT_PATH` is
not set. It creates parent directories as needed, then reads the file back
and asserts it holds exactly one non-blank line of 1–199 characters before
printing the line and its character count.

The winning line's angle is expiry-date bookkeeping: the packet, eaten at
2:12 a.m. as the third packet that week ahead of a 9 a.m. deadline, calmly
notes that its own best-before date is March 2027 while his was last
Tuesday — a two-star verdict delivered in the packet's own label language.

The module docstring in `main.py` records the mock-judge comparison of four
candidate lines against the bounty's five judging criteria, why the winning
line won, and a second revision round in which a fresh challenger line was
drafted and judged against the winner before the winner was kept.

## Run

```sh
python3 main.py
# or, to choose the output file:
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
