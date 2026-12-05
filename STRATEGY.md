# Strategy — The Hundred-Play Pitch Jam

## Competition
- Slug: `u-stephenc98-the-hundred-play-pitch-jam-03cea4bd`
- Prize pool: $2 (1st $0.63, 10 paid places). Deadline: Tue Dec 8 2026, 23:35 WIB.
- 369 submissions already; blind rounds run during development, next round cutoff 2026-12-06T04:34:25Z (11:34 WIB).
- Judge: AI pairwise comparison, weighing **replayability first**, then originality, clarity, buildability. Gate: UTF-8 text, 1–800 chars, not whitespace-only. Entry: exactly four lines (Name / Hook / Core loop / Why replay), ≤120 words and ≤800 chars.
- Tie-breaks favour the **smaller text** (fewer bytes), then earlier receipt — so brevity is a real edge, not just style.

## The pitch: Junkyard Golem
A build-a-golem brawler where the fun is the parts, not the plan: you bolt a fighter together from the junkyard's daily scrap and it brawls with a personality you never designed.

## Why this wins on the judge's criteria, in order
1. **Replayability (weighted first): three concrete systems, not a promise.**
   - A **daily seed** deals a fresh scrap pile every run — a reason to come back tomorrow, not just "one more run".
   - Parts **fuse into unplanned hybrids** — emergent combos the player discovers, so runs diverge by accident as well as by choice.
   - A **legacy loop**: your retired champion is dismantled into tomorrow's scrap — every run feeds the next one, so quitting still progresses the game.
2. **Originality:** the twist is specific (scrap-part golem with an emergent personality), not a generic label — no "roguelike", "sandbox", or borrowed game named anywhere.
3. **Clarity:** the hook is one sentence; the first 30 seconds are a picture (grab three parts, snap them on, shove it in the pit — toaster arm firing crumbs, umbrella leg gliding). A reader can retell it to a friend.
4. **Buildability:** the scope is deliberately small — one arena, one golem, a parts table. A small team could prototype it in days.

## Deliberate choices
- **Short labels** (`Name:`, `Hook:`, `Core loop:`, `Why replay:`) so the judge can see all four required parts at a glance — a pitch missing a line loses outright.
- **542 chars / 96 words**: comfortably inside both caps, and small for the byte-count tie-break. Length for its own sake does not count, so every line earns its place.
- **No genre labels, no borrowed IP, no feature list** — the judge brief explicitly penalises all three.
- **Deterministic program**: fixed text, validated in code (4 lines, char/word caps, hook-is-one-sentence assertion), re-read after writing. Two runs produce byte-identical output (sha256 `6c7a2551948501bff8417f3030dee69db4f413c813437e0710a49edb62d6abfc`).

## Risks
- $2 pool, 369+ entrants, pairwise judge with no fixed temperature — verdicts vary run to run. This is a cheap lottery ticket, not a bankable win; the entry cost is one build.
- The judge may read the em-dash in the replay line as stylistic; it is a single character and costs nothing against the caps.
