# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b16-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b16-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**: 50 stories
across 15+ regions — 3 heroes, 10 cards, 37 more in ALSO.

## The day in three stories

- **Macy's 100th Thanksgiving Parade postponed** — first weather postponement
  ever; gusts hit 60 mph in New York, parade moves to Saturday 28 Nov, 08:30 ET.
- **Two tankers hit by mines in Hormuz, IRGC claims** — a supertanker carrying
  2 million barrels; Brent rose to $93.8.
- **Markets rebound on tariff relief** — STOXX +1.6% as Trump's 14-partner
  tariff salvo lands softer than feared; new duties will not stack on July's.

## Layout (V14)

Masthead on top, a two-line DATE CHECK, then a full-height vertical
**timeline rail on the left** (overnight → evening), three hero columns,
10 cards in a 2×5 grid, a pinned world map at bottom-left and the ALSO
column at bottom-right. Every story carries a literal [C], [R] or [CL] tag
(confirmed / reported / claim). The DATE CHECK also lists what was
deliberately excluded because it happened on another day (COP31 failure
22 Nov, Shenzhou-24 launch 25 Nov, Cairo tanker 25 Nov, and more).

## How it is built

- `gen.py` (Pillow, build-time only) renders `entry.png` — 1024×1024.
  All text is measured with PIL font metrics and asserted to fit its box;
  every scene is drawn on its own layer the size of its art box and pasted,
  so no art ever covers text; labels sit in solid bands below the art.
- `main.py` is standard-library only (`os`/`shutil`): it copies `entry.png`
  into `MAKEFUN_OUTPUT_DIR`. The grader runs stdlib-only with no network,
  so the entry must not import Pillow or anything else.
- Verified with a stdlib-only venv simulation (no Pillow installed, different
  working directory, read-only repo copy, empty output dir): two runs exit 0
  and produce bytes identical to the committed `entry.png`.

## Verification

- entry.png: sha256 `e764ec5c78fce30321abd93a9644158974934c0b73bd80caf18c954e46605c8e`, `198571` bytes, 1024×1024 px.
- Stories: 3 heroes + 10 cards + 37 ALSO = 50.
- Regions: 15+ (US, Gulf/Hormuz, Ukraine, Russia, Gaza/Israel, Indonesia,
  UK, Germany, Thailand, North Korea, Malaysia, Kenya, Belarus, Estonia,
  and more).
- ALSO duplicate scan vs heroes/cards: 0 flags (threshold ≥3 shared
  distinctive words; every ALSO item is a different story or one additive
  detail of a hero/card story, never the same story twice).
- Build anchor: `makefun anchor 2990735241d762f35b379de6f965e2aa390a3a25 round 34313823`
  (verified at `makefun init`); payout wallet `7rJqdUZphD8EDAsB9fQga9GzApNChZZamXHzUpTC3mNL`.

## License

MIT — see `LICENSE`.
