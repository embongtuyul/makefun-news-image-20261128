# Saturday 28 November 2026 — The World in One Day (v2)

[![Competition](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![Rank](https://make.fun/badge/news-image-20261128/embongtuyul/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![Reward](https://make.fun/badge/news-image-20261128/embongtuyul/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A dense one-page front page summing up Saturday 28 November 2026 in
38 stories. This is version 2, rebuilt on the winner pattern from the
27 November final: three big lead cards on the top row, each with a
WHY IT MATTERS line; a numbers strip tied to the leads; brighter,
more detailed daylight art; three to four lines of body text on every
illustrated card; and an eleven-bucket region bar instead of seven.

## The day

- **Taiwan votes** — the KMT keeps Taipei and 11 of 22 posts; the DPP
  doubles its tally to 10, taking Taichung. WHY IT MATTERS: a divided
  island heads into 2028 with no clear mandate.
- **Victoria votes** — Labor loses after 12 years; Jess Wilson is set
  to become premier. WHY IT MATTERS: ends Australia's longest state
  Labor run; federal Labor takes note.
- **Kunar blast** — an explosion beside a school in Asadabad kills 10
  students and wounds about 110. WHY IT MATTERS: deadliest school
  blast in years; aid groups demand a munitions sweep.
- **Russia claims 1,246 drones downed** overnight; nine killed across
  Ukraine.
- **Macy's 100th parade** marches two days late after its first-ever
  weather postponement.
- **Black Friday online spend hits $13.1bn**, a record, up 11.1%.

## The numbers

The strip under the masthead carries the day's big figures, each tied
to a lead story: 11 KMT posts kept, 12 years of Labor rule ended,
10 killed in Kunar, 1,246 drones claimed downed, $13.1bn Black
Friday online spend, 100th Macy's parade. The UTC timeline strip
carries six timed events: ≈05:00 Kunar blast, 08:00 Taiwan polls
close, 09:30 Victoria concession, 13:30 Macy's parade, 17:30 LA
quake, 20:00 Libertadores kick-off.

Every story on the page happened or was first reported on Saturday
28 November 2026 (UTC). Stories from other days — the Kuwait drone
attack, the MSF Gaza strike, the Kenya cult verdict, the German
budget, the Spain vote, the Pacific Archer, the COP31 collapse, the
Nizhyn strike — are listed only in the DATE CHECK box, never on the
board.

## Story count — 38

| Region | Stories |
| --- | ---: |
| Europe | 8 |
| N. America | 5 |
| E. Asia | 4 |
| Middle East | 4 |
| Latin America | 4 |
| Africa | 3 |
| Oceania | 3 |
| World | 3 |
| E. Europe | 2 |
| S. Asia | 1 |
| SE Asia | 1 |

Sport: 6 stories (Palmeiras, Malinin, Russell, Alavés, Matildas,
North Melbourne). Science and space: 2 (Denisovan remains, the Event
Horizon Telescope's black hole jet). Every illustrated card carries a
certainty badge — OFFICIAL, CONFIRMED, REPORTED or CLAIM — explained
in the footer legend, and every lead card carries a WHY IT MATTERS
line stating the consequence in one sentence.

## How it is built

`entry.jpg` is the finished 1024×1024 front page, drawn with flat
vector-style scenes in a bright daylight palette (13 drawn scenes:
Taipei 101, the Melbourne skyline, the Kunar schoolyard, night
drones, the parade balloons, the wedding hall, the quake crack, the
rotation table, the interceptor, the migrant boat, the stadium, the
vaccine flasks, the market chart). `main.py` is a
standard-library-only copier: it copies `entry.jpg` to
`$MAKEFUN_OUTPUT_DIR/entry.png` byte for byte, so the output is
identical on every run.

## What changed from v1

- Three lead cards across the top row (Taiwan, Victoria, Kunar) instead
  of one hero plus a map; Kunar was buried at position 12 in v1.
- WHY IT MATTERS under every lead card (v1 had none).
- A numbers strip tied to the leads (v1 had none).
- Eleven region buckets instead of seven; Europe split into Europe and
  E. Europe, Asia split into E. Asia, SE Asia and S. Asia.
- Brighter, more detailed daylight art on every card (v1 art was
  dark and flat on several cards).
- Three to four lines of body text per illustrated card (v1 had two).
- The UTC timeline strip carries six timed events instead of four
  cramped ones, so the day reads as a sequence, not a list.

## Files

- `entry.jpg` — the front page (1024×1024)
- `main.py` — stdlib-only copier to `$MAKEFUN_OUTPUT_DIR/entry.png`
- `README.md` — this file
- `.makefun/owner.json` — entry owner wallet
- `LICENSE` — MIT

## Bounty

[news-image-20261128 on make.fun](https://make.fun/bounty/news-image-20261128)
