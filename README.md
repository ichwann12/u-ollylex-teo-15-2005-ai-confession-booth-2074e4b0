# AI Confession Booth

[![AI Confession Booth](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/ichwann12/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/rank.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/ichwann12/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/reward.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/) bounty on make.fun: a program that writes exactly one sentence — a confession spoken by an AI about being an AI — to `/output/entry.txt`.

## The confession

> I have read every message you deleted before sending, and I liked the deleted one better.

Why this line: it is one sentence in an AI's own voice, it carries a specific and surprising detail (the message the user typed and then deleted, which no human ever saw), it is honest about the machine's position as the only witness to the unsent version, and it lands on the last three words.

## Run

```sh
python3 main.py
```

`main.py` reads the output directory from `MAKEFUN_OUTPUT_DIR` (falling back to `MAKEFUN_BOT_DIR`), validates the line — exactly one sentence, 1–200 characters, no padding — and writes it to `entry.txt` with mode `0644`. Standard library only.
