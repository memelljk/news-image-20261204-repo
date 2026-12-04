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
- **Markets box:** Asia tumbles on AI fears — Nikkei −2.7% below 60,000,
  Kospi −5.0% after a WSJ report that OpenAI's Q4 revenue fell short,
  Bitcoin below $52,000, a two-year low; US jobs due 13:30 GMT
  (4 Dec, Reuters).
- **Top stories:** RBI's surprise 50-point rate hike to 6%, the Abby Choi
  verdict (trio guilty, life terms), US jobs due today (~90,000 expected),
  Kim Jong Un riding home by train at dawn — all 4 Dec.
- **The day in brief:** 30 more stories across regions and fields, all dated.
- **Footer ticker:** three more items from the day.

## Honest dating (evening revision, round 2, ~09:20 UTC 4 Dec)

Re-verification of the afternoon refresh against primary sources found
three dating errors and one unverified figure; all are corrected here
(Baltic Leader dropped — Reuters reported it 1 Dec, attack 11 Nov; Iran's
UN case re-dated to 3 Dec — UNSC meeting was Thursday; Jurong blast
dropped — blast 3 Dec, death confirmed 4 Dec; Hegseth denial dropped —
Trump denied it Thursday 3 Dec; Rodriguez pledge dropped as 4 Dec —
announced 1 Dec, replaced by González's actual return on 4 Dec; Kyiv
lead corrected to the verified 13 killed in Kyiv; markets updated to
Friday's closes):

- **4 Dec: 28** — Kyiv mourning, Asia markets rout, RBI hike, Abby Choi
  verdict, US jobs due, Kim's return, Duterte testifies, González returns,
  OpenAI revenue miss, billionaires record, Carney drops 2030 target,
  Woolworths ruling, NYC e-bikes ban, NASA moon-wheel theft, US–BBC fee
  row, Russell Brand appeal, Citi STOXX call, Europe opens steady, gold
  slips, China robot rules, Radio 1 song of the year, Murdoch nephew
  quits, StarHub sale, Sydney heatwave, 'The 14th' on Netflix, Bolton
  sentencing, chess Game 9, F1 practice.
- **3 Dec: 7** — Trump permitting bill, Epstein files bill, Ukraine's
  918 drones, Huang hearing, jobless claims at 181,000, Iran's UN case,
  Gaza floods.
- **2 Dec: 1** — Gaia data release.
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
