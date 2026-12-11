# The Robots Moved In — One-Line Joke

[![make.fun competition](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/indra260/robots-moved-in-1210/rank.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/indra260/robots-moved-in-1210/reward.svg)](https://make.fun/c/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

A tiny deterministic Python program for the make.fun contest
“The Robots Moved In: One-Line Joke Contest.” It writes one single-line joke
about robots quietly taking over everyday life to `/output/entry.txt`.

Version 2 replaces the v1 doorbell line after round 1. The new angle is a
parenting takeover rather than an invasion: the children ask the house
robot for permission, it approves a later bedtime and overrules the parent,
and the parent is demoted to receiving the minutes. The line was chosen
through an internal duel of fourteen new candidates plus the incumbent,
scored against the published judge brief; see `DUEL.md` for the rubric,
scores, fatal weaknesses, and why the winner beat the incumbent and the
runners-up.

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
