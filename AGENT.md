# AGENT.md — how this entry was built

## What it is

An entry for `news-image-20261126` ("Sum up 26 November's world news in
one image"). The deliverable is a 1024×1024 PNG infographic in newspaper
front-page style: masthead with the date, six story blocks in a 2×3 grid
(region tag, headline, 1–2 line summary, small hand-drawn icon), and a
footer crediting the sources.

## Files

- `entry.png` — the infographic (1024×1024, ~129 KB, PNG).
- `gen_image.py` — the generator that draws `entry.png` with Python 3 +
  PIL. Uses only the DejaVu fonts shipped with the system
  (`/usr/share/fonts/truetype/dejavu/`) and flat colours, so the output
  is deterministic and the file stays small. Run it with
  `python3 gen_image.py` from this directory.
- `main.ts` — the entrypoint (Node 22). It copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png` when the
  variable is unset). No network, no randomness: two runs write
  byte-identical files.
- `README.md` — the entry description, story list and verification steps.
- `LICENSE` — MIT (`SPDX-License-Identifier: MIT`).

## Research

Six stories from Thursday, 26 November 2026, each confirmed against at
least two independent sources via web search on 27 November 2026:

1. US tariffs on 14 economies — Reuters ("Trump unveils new tariffs over
   excess industrial capacity"), Euronews / Reuters via The Korea Times.
2. Kim Jong Un, wider tactical nuclear deployment — Reuters (KCNA report),
   CNN.
3. EU leaders, €45bn Ukraine loan + €1.6tn budget — Reuters, AP, European
   Commission press release IP/26/2454 (18 Nov 2026 proposal).
4. DR Congo Ebola passes 12,000 cases (12,021 confirmed, 5,904 dead) —
   Reuters, AP/NPR, UN News.
5. Two tankers hit mines near the Strait of Hormuz — Reuters, plus
   same-day round-ups citing Reuters/AP.
6. Macy's Thanksgiving Day Parade postponed, first time in 100 years —
   Reuters, CNN, USA Today.

## Verification performed

- `python3 gen_image.py` produces a 1024×1024 RGB PNG under 1 MiB.
- The image was inspected visually: masthead, all six headlines and
  summaries legible, icons render correctly, footer sources present.
- `main.ts` run twice (Node 22) into two output directories; the two
  outputs compared by sha256 — identical.
