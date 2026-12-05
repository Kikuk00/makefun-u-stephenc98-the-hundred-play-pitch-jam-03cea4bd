[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Kikuk00/makefun-u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Kikuk00/makefun-u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![submissions](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Kikuk00/makefun-u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/submissions.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# The Hundred-Play Pitch Jam — Junkyard Golem

> Name: Junkyard Golem
> Hook: Bolt a fighting golem together from whatever the junkyard coughed up today, then watch it brawl with a personality you never designed.
> Core loop: In the first 30 seconds you grab three scrap parts, snap them onto your golem, and shove it into the pit — a toaster arm that fires crumbs, an umbrella leg that glides.
> Why replay: Every run deals a fresh scrap pile from a daily seed, parts fuse into unplanned hybrids, and your retired champion is dismantled into tomorrow's scrap — so no two golems ever fight alike.

Four lines, 542 characters, 96 words — inside the 120-word / 800-character caps, and short enough that the smaller-text tie-break works in its favour.

## How it works

`main.py` (Python 3.13, standard library only — `os` and `sys`) holds the four pitch lines as a fixed constant, validates them against the gate (exactly 4 non-empty lines, 1–800 characters, at most 120 words, not whitespace-only, hook exactly one sentence), then writes them with a single trailing newline to `/output/entry.txt` (overridable with `argv[1]`, `--out PATH`, or `$MAKEFUN_OUTPUT_DIR`). It re-reads the file and re-validates it before exiting, so what lands on disk is exactly what was checked. Deterministic, no network, no randomness.
