#!/usr/bin/env python3
"""Roast Your Wi-Fi — make.fun entry (program/v1).

Writes one original line roasting my own Wi-Fi to /output/entry.txt.

The joke: my Wi-Fi is a show-off. It parades full signal bars while
delivering zero actual internet — all flex, no follow-through. The
bodybuilder image lands because everyone has met that exact betrayal:
the bars lie, the page spins, and the connection collapses the moment
you actually need it. One breath, one image, one punch.
"""

import os
from pathlib import Path

# Candidate lines, scored honestly on the judge's criteria:
#   hit      — roasts my Wi-Fi and a precise, recognisable betrayal
#   surprise — a fresh angle, not the tired slower-than-a-snail line
#   rhythm   — fits one breath, punch lands at the end
# Scores are 0-5 per axis; the winner is the highest total, ties broken
# by the earliest candidate so the choice is fully deterministic.
CANDIDATES = [
    {
        "text": (
            "My Wi-Fi shows full bars and no internet "
            "\u2014 a bodybuilder who faints while carrying the groceries."
        ),
        "hit": 5,
        "surprise": 5,
        "rhythm": 5,
    },
    {
        "text": (
            "My Wi-Fi ghosts me mid-sentence, then reconnects "
            "just to watch me beg."
        ),
        "hit": 4,
        "surprise": 3,
        "rhythm": 4,
    },
    {
        "text": (
            "My router only works in one corner, like a cat "
            "that only loves me near the fridge."
        ),
        "hit": 4,
        "surprise": 4,
        "rhythm": 3,
    },
]


def score(candidate):
    """Total score across the three judged axes."""
    return candidate["hit"] + candidate["surprise"] + candidate["rhythm"]


def pick_winner(candidates):
    """Highest total wins; earliest candidate breaks ties."""
    best = None
    best_score = -1
    for candidate in candidates:
        total = score(candidate)
        if total > best_score:
            best = candidate
            best_score = total
    return best


def main():
    winner = pick_winner(CANDIDATES)
    text = winner["text"]

    # The gate: UTF-8, 1-180 characters, not only whitespace, one line.
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
