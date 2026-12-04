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
- **Markets box:** Asia tumbles as Bitcoin sinks — Nikkei −2.7%, Kospi
  −3.1%, Bitcoin below $52,000, a two-year low; US jobs due 13:30 GMT
  (4 Dec, Reuters).
- **Top stories:** RBI's surprise 50-point rate hike to 6%, the Abby Choi
  verdict (trio guilty, life terms), US jobs due today (~90,000 expected),
  Kim Jong Un riding home by train at dawn — all 4 Dec.
- **The day in brief:** 30 more stories across regions and fields, all dated.
- **Footer ticker:** three more items from the day.

## Honest dating (afternoon refresh, ~09:15 UTC 4 Dec)

The morning edition had only 5 of 36 stories truly dated 4 December — the
day was two hours old in UTC. This refresh replaces 2–3 Dec stories with
events that happened, were announced, or were first reported on 4 Dec 2026
(Europe's day, Asia's Friday session, and US items due today):

- **4 Dec: 19** — Kyiv mourning, Asia markets rout, RBI hike, Abby Choi
  verdict, US jobs due, Kim's return, Iran's UN case, Bolton sentencing,
  chess Game 9, F1 practice, Sara Duterte testifies, Jurong blast death,
  StarHub sale, Sydney heatwave, 'The 14th' on Netflix, Baltic Leader,
  Venezuela prisoner pledge, Trump–Hegseth, Gaza floods.
- **3 Dec: 13** — still-running big stories (González returns, Gaza force,
  Trump permitting bill, Huang hearing, Tiger's 77, Ukraine drones, El Niño,
  UAE–Sudan, Syria navy chief, Epstein bill, Supreme Court, jobless claims,
  NSA warning).
- **2 Dec: 4** — Gaia data release, UN Africa hunger appeal, ADB Bangladesh,
  Tencent chips shift.
- **Before 2 Dec: 0.** Nothing is labelled 4 Dec unless its event,
  announcement, release or first report falls on 4 Dec 2026. Items scheduled
  later today are worded as happening/due today, with no invented outcome.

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
