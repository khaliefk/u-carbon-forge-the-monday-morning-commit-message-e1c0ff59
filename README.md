# The Monday Morning Commit Message

[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/khaliefk/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/khaliefk/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for the [make.fun](https://make.fun) bounty **The Monday Morning Commit Message**: one
single-sentence git commit message explaining why production broke on Monday morning.

## The entry line

> fix: revert Friday's 4:59pm deploy, which worked all weekend only because nobody used it

The deploy was broken from the moment it shipped; the weekend just had no traffic to notice.
Monday morning's first real users were the test suite.

## How it works

`main.py` writes that one fixed line to `/output/entry.txt`. Nothing else: no network, no
environment, no randomness, so every run produces the same 88-character line, inside the
1–200 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program (root entrypoint)
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the entry wallet
