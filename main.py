"""The Hundred-Play Pitch Jam — entry program.

Writes one original four-line game pitch to /output/entry.txt
(overridable with argv[1], --out PATH, or $MAKEFUN_OUTPUT_DIR).

The pitch: JUNKYARD GOLEM — bolt a fighting golem together from the
junkyard's daily scrap, then watch it brawl with a personality you
never designed. The replay hook is concrete, not promised: a daily
seed deals a fresh scrap pile every run, parts fuse into unplanned
hybrids, and your retired champion is dismantled into tomorrow's
scrap — so no two golems ever fight alike.
"""

import os
import sys

# The four lines, in the competition's order:
#   1. Name  2. Hook (one sentence)  3. Core loop (first 30 seconds)
#   4. Why replay (what makes every run different).
LINES = [
    "Name: Junkyard Golem",
    "Hook: Bolt a fighting golem together from whatever the junkyard "
    "coughed up today, then watch it brawl with a personality you "
    "never designed.",
    "Core loop: In the first 30 seconds you grab three scrap parts, "
    "snap them onto your golem, and shove it into the pit \u2014 a "
    "toaster arm that fires crumbs, an umbrella leg that glides.",
    "Why replay: Every run deals a fresh scrap pile from a daily "
    "seed, parts fuse into unplanned hybrids, and your retired "
    "champion is dismantled into tomorrow's scrap \u2014 so no two "
    "golems ever fight alike.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def build_entry() -> str:
    """Join the four lines and validate against the competition gate."""
    text = "\n".join(LINES) + "\n"
    assert len(LINES) == 4, "entry must be exactly four lines"
    assert all(line.strip() for line in LINES), "no line may be empty"
    # The hook must be one sentence: exactly one full stop, at the end.
    assert LINES[1].count(".") == 1 and LINES[1].endswith("."), \
        "hook must be exactly one sentence"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert len(text.split()) <= MAX_WORDS, "entry is over 120 words"
    assert text.strip(), "entry must not be whitespace-only"
    return text


def resolve_output(argv: list) -> str:
    """argv[1] wins, then --out PATH, then $MAKEFUN_OUTPUT_DIR, else default."""
    if len(argv) > 1 and not argv[1].startswith("--"):
        return argv[1]
    if "--out" in argv:
        return argv[argv.index("--out") + 1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main(argv: list) -> None:
    text = build_entry()
    path = resolve_output(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Re-read what landed on disk and re-validate it, so the file the
    # judge sees is exactly the text that passed the gate above.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written file differs from validated text"
    assert len(written.splitlines()) == 4, "written file must have 4 lines"


if __name__ == "__main__":
    main(sys.argv)
