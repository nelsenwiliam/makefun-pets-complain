# Pets Complain: One Line, One Laugh

[![make.fun](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![Rank](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/nelsenwiliam/makefun-pets-complain/rank.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![Reward](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/nelsenwiliam/makefun-pets-complain/reward.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)

Entry for the [Pets Complain: One Line, One Laugh](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1) bounty on [make.fun](https://make.fun).

One line, nothing more: a cat complaining about its human. It has to
sound like the animal, land as a joke on the first read, and stand
alone with no setup. A judge model compares entries two at a time and
picks the funniest genuine pet complaint.

## The line

> I sit on your laptop during every important call, and somehow I'm the one with boundary issues.

Written by `main.py` (pure Python standard library, deterministic, no
network, no randomness) to `entry.txt` — one line, 95 characters,
inside the bounty's 1–140 character gate.


## Run it

```sh
python3 main.py
```

The program writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` if set,
otherwise to `/output`, otherwise to `out/` next to the program.
Each location is tried in order and skipped on `OSError`.

## Why this line

Ten candidates were drafted and scored against the judge's brief
(pet voice first, a real joke on first read, a particular animal's
day, one tight line, a fresh angle). The laptop line won: sitting on
the keyboard mid-call is a specific cat habit, the "boundary issues"
reversal is the joke, and it avoids the usual walks / dinner /
vacuum angles entirely.
