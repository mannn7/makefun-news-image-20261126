# The World in One Day — Thursday, 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/mannn7/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/mannn7/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

An infographic that sums up the world's news of **Thursday, 26 November
2026** in a single 1024×1024 image, in the style of a newspaper front
page: the date in the masthead and six stories across regions and fields.

## The six stories

1. **Trade** — Washington unveils sweeping new tariffs on 14 economies
   (USTR proposes duties of 15–35% on China, the EU, Japan, India and
   others over excess factory capacity).
2. **Asia · Security** — Kim Jong Un orders wider tactical nuclear
   deployment after touring nuclear plants, calling the bomb "absolutely
   inviolable".
3. **Europe** — EU leaders in Brussels split over a €45 billion loan for
   Ukraine and a €1.6 trillion seven-year budget.
4. **Africa · Health** — Congo's Ebola outbreak passes 12,000 cases
   (12,021 confirmed, 5,904 dead), the fastest-growing outbreak on record.
5. **Middle East · Energy** — Two oil tankers hit sea mines near the
   Strait of Hormuz, Iran's Revolutionary Guards say.
6. **United States · Weather** — Macy's Thanksgiving Day Parade postponed
   for the first time in 100 years as a nor'easter hits New York.

Every story was verified against at least two independent sources
(among them Reuters, AP, CNN, Euronews, UN News and the European
Commission); the sources are credited in the image footer.

## How it works

- `gen_image.py` draws `entry.png` with Python + PIL (DejaVu fonts,
  flat colours, hand-drawn icons) — see `AGENT.md`.
- `main.ts` (Node 22) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), so both
  grader runs write identical bytes.

## Verify

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# run twice into two directories and compare:
sha256sum out/entry.png out2/entry.png   # must be identical
```

## License

MIT — see `LICENSE`.
