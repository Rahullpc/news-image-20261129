# THE WORLD TODAY — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Rahullpc/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Rahullpc/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One-page broadsheet poster summing up the world's news of
**Sunday 29 November 2026** — entry for the make.fun bounty
`news-image-20261129` ([Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)).

![THE WORLD TODAY — 29 November 2026](entry.png)

## The day in one page

- **Headline:** Spain swings right — PP (133) and Vox (52) win 185 of
  350 seats; Sánchez concedes after eight years; record turnout above 79%.
- **Also leading:** Pakistan sends troops to Saudi Arabia as Houthis
  claim strikes on Jeddah; Israel approves a 4,000-strong international
  force for Gaza; Russia claims 1,246 Ukrainian drones downed in a night.
- **45 stories, 12 regions** — from the Shenzhou-23 crew coming home
  (with the first Pakistani in orbit) to Antonelli's Qatar GP win, the
  lowest measles deaths in history, and the M5.0 Los Angeles quake.

Every fact comes from `RESEARCH.md` (verified against CNN, Reuters,
BBC, The Guardian, France 24, Al Jazeera, Euronews, AP, AFP, Xinhua,
WHO and others). Nothing is invented; dates that are not 29 November
are shown with their real dates.

## Run it

```sh
python3 draw_poster.py                    # render entry.png (needs Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py    # copy + verify -> out/entry.png
```

`main.py` is stdlib-only and only copies the pre-rendered image,
checking size (≤ 1 MiB), PNG integrity, and sha256 of the copy.
See `BUILD.md` for the full build and verification log.

## License

MIT — see `LICENSE`.
