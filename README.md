[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/VeeGee27/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/VeeGee27/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# THE WORLD — Wednesday 25 November 2026

One image summing up the world's news of **Wednesday 25 November 2026**:
**42 stories across 9 regions** — every story happened or was first reported
that day, verified against its original source (Reuters, AP, BBC, BEA,
Xinhua, KCNA, AFP, pm.gov.au).

## The front page

- **Heroes** — Shenzhou-24 launches, first Pakistani in orbit; Trump/USTR
  slaps tariffs on 14 partners; Wall Street whipsaw as the Dow erases its
  plunge.
- **Mids 4–16** — Hormuz tanker mines, the BBC/Rosstat leak (490,334 Russian
  soldiers dead), the Iowa lead-azide detonation, North Korea closing the
  Swiss office, the Asia markets crash, Q3 GDP 4.3%, the Ras Tanura claim,
  the Hodeidah strikes, the Solomon Islands–Australia treaty, Poundland,
  the Bangladesh wage rise, the Cessna crash, Nvidia's rout.
- **Briefs 17–42** — one line each, hard fact + number.
- **World map** — 10 numbered pins, each matching its story number.
- **Stat strip** — 25 Nov market closes only (S&P, Nasdaq, Dow, Kospi,
  Nikkei, Brent, Bitcoin, Nvidia). No gold figure: sources conflicted.
- **DATE CHECK** — 21 big stories deliberately left out because they
  happened on another day (Huawei verdict, Huang apology, Merkury sinking,
  COP31 collapse, and more), each with its true date.

## How it runs

`main.py` is stdlib-only (os, shutil, sys). It copies the pre-rendered
`entry.png` to `$MAKEFUN_OUTPUT_DIR` and byte-verifies the copy. It draws
nothing at grading time. The image was rendered ahead of time by a
separate build script (deterministic — two runs write identical bytes).

## Files

- `entry.png` — the front page (1024×1024, ≤1 MiB)
- `main.py` — the entrypoint (stdlib only)
- `README.md` — this file
- `LICENSE` — MIT
- `prompt.txt` — the prompt that started this build
