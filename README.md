# worst-advice-followed-v2
[![make.fun · u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/tungviperls-rgb/worst-advice-followed/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/tungviperls-rgb/worst-advice-followed/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

One line, and only one line: the worst advice ever actually followed,
plus what it cost. The entry quotes the advice, shows it being
followed in a single scene, and lands the price in the same breath —
a partner keeps the bakery on page 9, the narrator keeps the debt on
page 10.

Competition: https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460

## The entry

> 'Never read contracts, trust people,' my partner said; I signed
> blind: page 9 gave him our bakery, page 10 left me its $31,000 debt.

That is 132 characters and 132 bytes (pure ASCII), inside the
1–140 character gate with margin to spare. No paragraphs, no lists,
no second line.

## How it was chosen

Twenty genuinely different variants — different scenes, mechanisms,
and prices, not rewordings — competed internally in `variants.md`.
Each was scored on scene, twist, cost, and compression, with byte and
character counts recorded for every line. Only the winner ships.

## Run it

```sh
python3 main.py
```

The program writes the line to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR`, creating the directory if needed and falling
back to `./output` when the variable is unset. It also prints the
line to stdout. Standard library only; the output file is mode 0644.
Before writing, it validates that the entry is a single line within
the character and byte budget, so a future edit cannot silently
break the gate.

## Files

- `main.py` — writes and prints the entry.
- `variants.md` — the internal competition and scoring notes.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the payout wallet for this entry.
