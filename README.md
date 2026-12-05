# The World front page: Saturday 5 December 2026 in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kertsada-cyber-crime/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kertsada-cyber-crime/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for make.fun bounty [news-image-20261205](https://make.fun/bounty/news-image-20261205) — sum up 5 December 2026's world news in one image.

![The World — Saturday 5 December 2026](entry.png)

## What it is

An original newspaper front page, "THE WORLD", drawn with Python (PIL) by `gen_image.py`: 15 verified stories from six continents — gunmen storm the Reko Diq copper mine in Pakistan (five killed, about two dozen hostages held, 950+ secured), a tunnel fire kills 26 in Fujian, China, a third tanker is hit off Fujairah in two days, a US F-16 crashes near the Strait of Hormuz and its pilot is rescued, a blast kills five at Russia's Sarov nuclear centre, a Russian strike hits a Kyiv shopping centre, and more. Every fact is sourced (Reuters, AP, BBC, Xinhua, UKMTO) and dated 5 December 2026; no photos of real people, drawings only.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`. No network. Deterministic: two runs write byte-identical output.

```sh
python3 main.py
```

## Verification

- `python3 gen_image.py` regenerates `entry.png` (1024×1024 PNG, < 1 MiB) with the same bytes every time.
- `python3 main.py` run twice writes byte-identical `/output/entry.png`.
- All 15 stories are verified against Reuters, AP, BBC, Xinhua, and UKMTO for 5 December 2026.

## Files

- `main.py` — entrypoint
- `gen_image.py` — draws `entry.png` (1024×1024 PNG, < 1 MiB)
- `entry.png` — the front page
- `LICENSE` — MIT

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/news-image-20261205)
