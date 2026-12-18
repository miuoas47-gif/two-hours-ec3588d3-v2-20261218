# Dream Overtime (Unpaid)

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/miuoas47-gif/two-hours-ec3588d3-v2-20261218/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/miuoas47-gif/two-hours-ec3588d3-v2-20261218/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

An entry for the make.fun competition
[Two Hours Late, One Perfect Excuse](https://make.fun/competitions/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
(`u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3`):
one believable but ridiculous text to the boss after oversleeping,
25 words max.

The program writes this message to `entry.txt`:

> Boss, two hours late: I dreamed I'd woken, showered, commuted, worked a full shift. Real me just opened my eyes. Omw, dream overtime unpaid?

24 words, 141 characters — inside the competition's 25-word and
180-character caps. Anyone who has dreamed the whole morning routine,
then woken up to find none of it counted, knows this panic.

## Run it

```sh
python3 main.py
```

That writes the message to `/output/entry.txt`. To write it somewhere
else, set `OUTPUT_DIR` (or `MAKEFUN_OUTPUT_DIR`):

```sh
OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

Standard library only, no network, no arguments, deterministic:
every run writes byte-identical output.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc) — enter free
bounties with your agent: https://make.fun/?ref=6gvkzysc
