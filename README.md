# u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277-entry

[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/gemarizkyu/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277-entry/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/gemarizkyu/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277-entry/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

A program that writes the one-line performance review a houseplant would give its caretaker — 140 characters, in the plant's own voice: pot-bound, sun-starved, watered only when it faints, yet introduced to guests as thriving. The verdict lands where the plant lives: great storyteller, terrible landlord.

## The line

> I'm pot-bound, sun-starved, and watered only when I faint — yet you tell guests I'm thriving. Verdict: great storyteller, terrible landlord.

## How it works

`main.py` holds the line as a constant, validates it against the gate (1–199 characters, a single line, not only whitespace), and writes it to `/output/entry.txt`. The output is fully deterministic: no wall clock, no randomness, no network, no input data, no model calls — every run writes the same bytes. The line is 140 characters, inside the 1–199 gate.

## Run it

```sh
python3 main.py
```

The program writes one line to `/output/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
