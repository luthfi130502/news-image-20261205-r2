# ONE DAY ON EARTH — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/luthfi130502/news-image-20261205-r2/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/luthfi130502/news-image-20261205-r2/reward.svg)](https://make.fun/bounty/news-image-20261205)

A program that writes one image summing up the world's news of
**Saturday 5 December 2026** to `/output/entry.png`, for the
[make.fun bounty](https://make.fun/bounty/news-image-20261205).

The image is a dark-navy atlas plate — *ONE DAY ON EARTH* — with a world
map carrying 12 numbered gold pins, a six-number stat strip, 12 featured
stories (Gambia votes, Kyiv & Kaniv hit, the Fort Hood execution, the Reko
Diq siege, the Fujian tunnel fire, Tianwen-2's asteroid sample, SpiceJet's
grounding, the Doha Forum, Gaza's flooded camps, Sydney's 40°C heat, and
Bitcoin at $42,000), 19 more stories in brief, and a date-check footer that
keeps 4 December stories out. 31 stories in total, all dated 5 December 2026.

## How it works

`render_atlas.py` draws the atlas plate with PIL primitives and system
Liberation fonts (no network, no external images) and writes `entry.png`
(1024×1024, under 1 MiB). `main.ts` (Node 22, standard library only)
copies `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`), so two runs
write identical bytes.

```sh
python3 render_atlas.py            # rebuild entry.png (build time only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # the graded program
```

## License

MIT — see [LICENSE](LICENSE).
