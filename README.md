# 4 December 2026 — World News in One Image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hzt1989/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hzt1989/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper-style front page that sums up 4 December 2026's world news in a
single 1024×1024 image: six stories, each with a small pictogram, a headline,
a short summary and its sources. No numbers are invented — every fact below
was reported on the day by the sources named.

## The six stories

1. **Russia bombs Kyiv for a third day** — A drone hit the Oasis shopping
   centre in Obolon, killing four people. At least eight died across Ukraine.
   Kyiv holds a day of mourning on Friday. *(Reuters, BBC)*
2. **González ends two years in exile** — Venezuelan opposition leader
   Edmundo González flew home to Caracas after two years in Spain, greeted by
   María Corina Machado and crowds chanting "elections now". *(AP, Reuters, BBC)*
3. **Serbia's ousted rulers boycott vote** — Vučić's party voted unanimously
   to skip the 27 December presidential election, clearing the way for
   student-backed Prof. Radomir Saičić. *(AP, Euronews)*
4. **Trump calls Nobel Prize "politically controlled"** — Norway declined to
   reappoint Nobel chair Jørgen Watne Frydnes. Trump called the prize
   politically controlled — proof, he said, of why he never won.
   *(Reuters, The Japan Times)*
5. **EU cuts asylum relocation pledges** — EU states agreed 30,000 relocations
   or €600 million in solidarity funds for 2027 — below the Commission's
   35,000 places or €700 million. *(Euronews)*
6. **Prosecutors seek five years for Bolton** — Former Trump adviser John
   Bolton is sentenced in Maryland today over classified documents.
   Prosecutors seek five years; lawyers want probation. *(AP, Reuters)*

## Files

- `make_image.py` — the generator. Python 3 + Pillow, no other dependencies.
  Draws the whole page (masthead, six cards, pictograms, footer) and writes
  `entry.png`. Deterministic: run it twice and the bytes are identical.
- `main.ts` — the entry point. Copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `./out/entry.png`). Node standard
  library only.
- `entry.png` — the finished image, 1024×1024.

## How to run

```sh
python3 make_image.py   # regenerate entry.png
node main.ts             # copy entry.png to ./out/entry.png
```

To write the output somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/dir node main.ts
```

## Licence

MIT — see `LICENSE`.
