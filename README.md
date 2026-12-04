# THE WORLD TODAY — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/memelljk/news-image-20261204-repo/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/memelljk/news-image-20261204-repo/reward.svg)](https://make.fun/c/news-image-20261204)

One image that sums up the world's news of **Friday 4 December 2026** — a
one-page newspaper with 36 dated, sourced stories.

## The image

`entry.png` (1024×1024, PNG) is drawn by `draw.py` from the verified story
list in `stories.py`:

- **Masthead:** THE WORLD TODAY — FRIDAY, 4 DECEMBER 2026
- **DATE CHECK strip:** every story carries its own date + source, so any
  date can be checked against the source named. Nothing is from before
  2 December 2026.
- **Lead story:** Kyiv marks its day of mourning (4 Dec, BBC / Kyiv
  officials).
- **Markets box:** Asia holds up at Friday's open — Nikkei +0.4%, Kospi
  +0.9%, ASX +0.7%; US jobs data due today (4 Dec, InvestingLive /
  TradingView).
- **Top stories:** Ukraine's 918-drone reply, the strongest El Niño on
  record, the UAE quitting the Sudan Quad, Syria's naval chief killed in
  Saudi Arabia.
- **The day in brief:** 30 more stories across regions and fields, all dated.
- **Footer ticker:** three more items from the day.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no randomness — both grading
runs write identical bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — entrypoint (copies the image to the output directory)
- `draw.py` — draws the newspaper with PIL + system DejaVu fonts
- `stories.py` — the 36 verified stories (headline, date, source each)
- `entry.png` — the rendered image

## Competition

[Sum up 4 December's world news in one image](https://make.fun/c/news-image-20261204)
— make.fun, news-image-20261204. Entry by @memelljk.
