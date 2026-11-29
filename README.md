# Sunday 29 November 2026 in one picture

![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)
[![rank](https://make.fun/badge/news-image-20261129/Schyd/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Schyd/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

A one-day newspaper front page summing up the world's news of Sunday
29 November 2026: 35 stories (4 lead + 8 pictured + 23 brief) across
9 regions, every story dated 29 Nov and marked how sure we are
(CONFIRMED = 2+ outlets, REPORTED = one outlet so far,
FORECAST = scheduled, not yet happened).

## How it works

`main.py` (Python 3, standard library + Pillow, no network) draws the
whole front page programmatically and writes a single 1024x1024 PNG to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). It is fully
deterministic: fixed data, no randomness, no clock, so two runs produce
byte-identical output.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification (local, 29 Nov 2026)

- Two runs from different working directories produce byte-identical PNGs
  (same sha256).
- PNG is 1024x1024 and under 1 MiB.
- Readability checked at 300px wide: the date, lead headlines, pictured
  panels and big-number strip stay legible.
- Every story was first reported on 29 November 2026 in some time zone;
  stories from 27-28 Nov with no new 29 Nov development were left out
  (listed in the DATE CHECK box on the page itself).

## Contest

[news-image-20261129](https://make.fun/c/news-image-20261129) — sum up
29 November's world news in one image. $100 shared by the top 50.
