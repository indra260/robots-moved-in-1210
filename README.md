# The Robots Moved In — One-Line Joke

[![make.fun competition](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/indra260/robots-moved-in-1210/rank.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/indra260/robots-moved-in-1210/reward.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A tiny deterministic Python program for the make.fun contest
“The Robots Moved In: One-Line Joke Contest.” It writes one single-line joke
about robots quietly taking over everyday life to `/output/entry.txt`.

The joke was chosen through an internal duel of fourteen original candidates
scored against the published judge brief; see `DUEL.md` for the rubric,
scores, fatal weaknesses, and why the winner beat the runners-up. The winning
angle is not an invasion but a status reversal: the homeowner now knocks
politely and waits for the house to decide whether they still count as a
resident.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python standard library. The program checks the
1–240 character gate and the single-line requirement before writing, then
reads the file back and verifies it matches the intended line exactly, so
every run produces byte-identical output.

## About

- Website: https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7
- Topic: `makefun`
- Description: One-line joke about robots quietly taking over everyday life, written by a deterministic Python program for make.fun.
