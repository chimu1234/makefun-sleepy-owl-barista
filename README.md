# Sleepy Owl Barista's First Latte Art: One Eye Open, Heart Leaning Left

[![Bounty](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![Rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/chimu1234/makefun-sleepy-owl-barista/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![Reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/chimu1234/makefun-sleepy-owl-barista/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

One picture of a tiny, sleepy owl barista in a cream cafe apron, one eye
half-shut under a drooping lid and the other wide and earnest, feathers
ruffled, carefully pouring steamed milk from a small steel pitcher into an
oversized ceramic mug. The foam heart of this first latte art came out
hilariously crooked: one lobe big and round, the other squished small, the
tip bent sideways. Warm dawn light, plain cafe wall, nothing else competing
for attention.

## Run

```sh
python3 main.py
```

Writes `entry.png` (1024x1024, at most 1 MiB) to `$MAKEFUN_OUTPUT_DIR` if
set, otherwise to `/output`. Pure Python standard library only, no network.
`main.py` verifies the shipped image against the official gate (PNG
signature, exact 1024x1024 IHDR dimensions, byte limit) before copying it,
and exits 0 without crashing if the output directory is read-only.

## Design rationale

- One big subject: the owl plus the oversized mug span about 80% of the
  frame width, so the half-shut eye, the milk stream and the crooked heart
  all read at thumbnail size.
- The gag is the heart itself: a recognizable foam heart, visibly lopsided,
  against dark coffee — the comedic payoff the brief asks for, with no
  extra props or secondary jokes. The single secondary detail is one tiny
  sleepy "Z" by the half-shut eye.
- Anchor words verbatim: the title carries "Sleepy Owl Barista" and
  "First Latte Art" exactly, followed by scene evidence, not an element
  list.
- Concept selection, scoring against past post-mortem lessons, and the two
  visual revision passes are in [candidates.md](candidates.md). The image
  generation prompt is in [prompt.txt](prompt.txt).

## Bounty facts

- Bounty: [Brewed to Perfection: A Sleepy Owl Barista's First Latte Art](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
- Prize: $2.01 across 5 places ($0.81 / $0.46 / $0.36 / $0.22 / $0.16)
- Entry fee: $0 (free to enter, verified against the official kit and the
  entry-fee endpoint, which reports no fee set)
- Gate: a program (`main.py`) writes `/output/entry.png`, a whole PNG or
  JPEG, at most 1 MiB, 1024x1024
- Deadline: Dec 20, 08:02 Beijing time; next blind round Dec 19, 08:02
  Beijing time
