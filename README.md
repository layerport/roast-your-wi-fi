# Roast Your Wi-Fi

Entry for the make.fun bounty **"One Line, No Mercy: Roast Your Wi-Fi"**
(https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6).

## The line

> My Wi-Fi shows full bars and no internet — a bodybuilder who faints while carrying the groceries.

97 characters, one line.

## Why this line

My Wi-Fi's signature betrayal is the lie of the full bars: the signal
looks perfect while nothing loads. The bodybuilder comparison makes that
betrayal visible in one image — all muscle, no stamina — and the punch
lands at the very end, when the strongman faints over something as
ordinary as groceries. It is a precise, recognisable complaint (everyone
has stared at full bars over a spinning page), a fresh angle rather than
the tired "slower than a snail" line, and it reads aloud in a single
breath. It is also easy to repeat at dinner.

## How it works

`main.py` (Python 3.13, standard library only) keeps a small table of
candidate roast lines, each scored honestly on the judge's criteria —
how hard it hits the Wi-Fi betrayal, how fresh the angle is, and how
well the rhythm carries the punch. The highest total wins (ties go to
the earliest candidate), so the choice is fully deterministic. The
winner is checked against the gate (UTF-8, 1–180 characters, one line,
not only whitespace) and written to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write somewhere else, e.g. `OUTPUT_DIR=/tmp/out python3 main.py`.

## License

MIT — see [LICENSE](LICENSE).
