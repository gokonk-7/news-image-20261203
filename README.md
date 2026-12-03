# The World in One Day — Thursday, 3 December 2026

Entry for the make.fun competition `news-image-20261203`
("Sum up 3 December's world news in one image", $100 pool).

## The image

A newspaper front page — **"THE WORLD IN ONE DAY"** — summing up
Thursday, 3 December 2026 in six stories plus a briefs strip:

- **Lead — Kim wraps up first state visit to China.** Kim Jong Un ends
  his three-day state visit (1–3 Dec) in Tianjin after a red-carpet
  welcome, talks and tea with Xi Jinping.
- **War in Ukraine — 24 killed as strikes hit Kyiv.** Russian drones
  hit the capital's historic centre on 2 Dec; the German embassy is
  damaged.
- **Obituary — World mourns "Oracle of Omaha".** Warren Buffett dies
  at 96; tributes pour in.
- **Climate — November: first month past 2°C.** Copernicus: November
  2026 averaged 2.05°C above pre-industrial levels, a first.
- **Migration — 224 die as boat capsizes.** A boat from Senegal to the
  Canary Islands sinks off Mauritania; 171 of 395 aboard survive.
- **India — vote today.** The Rajya Sabha votes on 3 Dec on the bill to
  expand the Lok Sabha to 850 seats and reserve a third of seats for
  women.
- **And in brief:** Pantone names "Aqua Splash" its 2027 colour,
  Oxford's Word of the Year is "slopaganda", and the world's largest
  wildlife crossing opens over LA's 101.

Every story was verified against live reporting (Reuters, AP, BBC,
Copernicus, Berkshire Hathaway, Xinhua/CCTV coverage) before drawing.

## Files

- `main.py` — the entry program (Python 3.13, stdlib only). Copies
  `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
- `entry.png` — the finished image, 1024×1024, under 1 MiB.
- `render.py` — the script that draws `entry.png` from the story data
  with Pillow (local render only; not run by the entry).
- `LICENSE` — MIT, copied from the kit starter.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write byte-identical output; no network is used.
