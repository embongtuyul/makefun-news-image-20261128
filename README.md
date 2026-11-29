# Saturday 28 November 2026 — The World in One Day

[![Competition](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![Rank](https://make.fun/badge/news-image-20261128/embongtuyul/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![Reward](https://make.fun/badge/news-image-20261128/embongtuyul/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A dense one-page front page summing up Saturday 28 November 2026 in
38 stories: 1 hero lead, 12 illustrated cards, 25 more stories with
their sources, a numbered-pin world map, a UTC timeline strip, a
region bar, and a DATE CHECK box that keeps other days' news off the
page.

## The day

- **Taiwan votes** — the KMT keeps Taipei and 11 of 22 posts; the DPP
  doubles its tally to 10, taking Taichung.
- **Victoria votes** — Labor loses after 12 years; Jess Wilson is set
  to become premier.
- **Kunar blast** — an explosion beside a school in Asadabad kills 10
  students and wounds about 110.
- **Russia claims 1,246 drones downed** overnight; nine killed across
  Ukraine.

Every story on the page happened or was first reported on Saturday
28 November 2026 (UTC). Stories from other days — the Kuwait drone
attack, the MSF Gaza strike, the Kenya cult verdict, the German
budget, the Spain vote, the Pacific Archer, the COP31 collapse, the
Nizhyn strike — are listed only in the DATE CHECK box, never on the
board.

## Story count — 38

| Region | Stories |
| --- | ---: |
| Europe | 10 |
| Americas | 9 |
| Asia | 7 |
| Middle East | 4 |
| Africa | 3 |
| Oceania | 3 |
| World | 2 |

Sport: 6 stories (Palmeiras, Malinin, Russell, Alavés, Matildas,
North Melbourne). Science and space: 2 (Denisovan remains, the Event
Horizon Telescope's black hole jet). Every illustrated card carries a
certainty badge — OFFICIAL, CONFIRMED, REPORTED or CLAIM — explained
in the footer legend.

## How it is built

`entry.jpg` is the finished 1024×1024 front page, drawn with flat
vector-style scenes (13 drawn scenes: Taipei 101, the Kunar blast,
night drones, the ballot box, the wedding hall, the parade balloons,
the market chart, the quake crack, the rotation table, the
interceptor, the migrant boat, the stadium, the vaccine flasks).
`main.py` is a standard-library-only copier: it copies `entry.jpg`
to `$MAKEFUN_OUTPUT_DIR/entry.png` byte for byte, so the output is
identical on every run.

## Files

- `entry.jpg` — the front page (1024×1024)
- `main.py` — stdlib-only copier to `$MAKEFUN_OUTPUT_DIR/entry.png`
- `README.md` — this file
- `.makefun/owner.json` — entry owner wallet
- `LICENSE` — MIT

## Bounty

[news-image-20261128 on make.fun](https://make.fun/bounty/news-image-20261128)
