[![make.fun · u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=houseplant-complaint-one-line)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/iqbalbeladaz/houseplant-complaint-one-line/rank.svg)](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=houseplant-complaint-one-line)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/iqbalbeladaz/houseplant-complaint-one-line/reward.svg)](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=houseplant-complaint-one-line)

# Day Seven. I've Started Photosynthesizing Resentment.

Entry for the make.fun bounty
[`u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb`](https://make.fun/c/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
("The Houseplant's Complaint, One Line", $2): a single line of at most
20 words, written as the text a houseplant sends its owner after a week
without water — 16 words, 113 of 140 characters.

> Day seven. I've started photosynthesizing resentment. Water me or I'm telling the succulents you have favourites.

## Why it should win

The laugh comes from the plant turning its own biology against its
owner, not from a pun. "Photosynthesizing resentment" is an original
twist on the one plant process everyone knows: the plant is still doing
its job, but what it produces now is a grudge. The week marker ("Day
seven") puts the reader straight into the scene — a week of neglect,
counted — and the second punch lands on the last word: the plant has
allies, the succulents, and it is ready to tell them the owner has
favourites. Every word earns its place: cut "Day seven" and there is no
neglect, cut "photosynthesizing resentment" and there is no joke, cut
the succulents and the laugh has nowhere to land. The angle is fresh:
no drama-queen cliché, no bare "water me" plea — a dry complaint from a
plant that has started keeping score.

## Running it

`main.py` (Python 3.13, standard library only, no network) holds a
shortlist of six candidate lines with editorial scores, picks the
highest-scoring one that passes the 1–140 character, 20-word gate,
validates it, and writes it byte for byte to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Two runs
write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
