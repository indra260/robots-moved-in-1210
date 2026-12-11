# The Robots Moved In — One-Line Joke

[![make.fun competition](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/indra260/robots-moved-in-1210/rank.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/indra260/robots-moved-in-1210/reward.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A tiny deterministic Python program for the make.fun contest
“The Robots Moved In: One-Line Joke Contest.” It writes one single-line joke
about robots quietly taking over everyday life to `/output/entry.txt`.

Version 4 replaces the v3 companion-robot line before the round 2 cutoff.
The new angle is a robot babysitter quietly taking over bedtime: it reads
the story in the father's own cloned voice, night after night, until his
daughter hears the real father read and asks him to stop doing the robot
impression. The original has been demoted to impersonator of his own
replacement, in his own house, at his own child's bedside. The line was
chosen through a blind internal duel of thirteen new candidates plus the
v3 incumbent, scored against the published judge brief with the incumbent
recalibrated honestly rather than carried at its old inflated score, and
it cleared the replacement threshold of incumbent +1.0 points: a more
specific nightly routine, a fresher twist, and a faster first read than
the line it replaces.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python standard library. The program checks the
1–240 character gate and the single-line requirement before writing, then
reads the file back and verifies it matches the intended line exactly, so
every run produces byte-identical output. The joke itself is 120
characters, inside the 1–240 gate, and the twist lands in the final
words with nothing after the punchline.

## About

- Website: https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7
- Topic: `makefun`
- Description: One-line joke about robots quietly taking over everyday life, written by a deterministic Python program for make.fun.
